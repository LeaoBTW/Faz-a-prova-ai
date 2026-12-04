-- Exclusão agendada de perfis temporários do Faz a prova AI (ex.: "psicologia").
--
-- Rode este arquivo inteiro uma vez no SQL Editor do projeto Supabase (pode rodar de novo: não apaga nada).
-- Depois copie a Project URL e a chave "anon public" para config/servidor.js.
--
-- Segurança: a tabela não tem políticas RLS, então a chave anon NÃO lê nem grava nela diretamente.
-- O site só chama as quatro funções abaixo, que:
--   * usam a hora do servidor (now()), então ninguém consegue agendar "no passado" para apagar na hora;
--   * só mexem em concursos já cadastrados na tabela (ninguém cria linhas novas);
--   * não deixam reagendar por cima de um agendamento em curso (o prazo não é empurrado com novos cliques);
--   * só deixam marcar como excluído depois que o prazo venceu.

create table if not exists public.exclusoes_agendadas (
  concurso      text primary key,
  dias          integer     not null default 7 check (dias between 1 and 60),
  agendado_em   timestamptz,
  cancelado_em  timestamptz,
  excluido_em   timestamptz,
  atualizado_em timestamptz not null default now()
);

alter table public.exclusoes_agendadas enable row level security;
revoke all on public.exclusoes_agendadas from anon, authenticated;

-- concursos temporários (um por linha)
insert into public.exclusoes_agendadas (concurso, dias) values ('psicologia', 7)
on conflict (concurso) do nothing;

-- registro de quem agendou/cancelou e quando (só leitura pelo painel do Supabase)
create table if not exists public.exclusoes_agendadas_log (
  id        bigint generated always as identity primary key,
  concurso  text        not null,
  acao      text        not null,
  em        timestamptz not null default now()
);
alter table public.exclusoes_agendadas_log enable row level security;
revoke all on public.exclusoes_agendadas_log from anon, authenticated;

create or replace function public.exclusao_estado_json(p_concurso text)
returns json
language sql stable security definer set search_path = public
as $$
  select json_build_object(
    'concurso', e.concurso,
    'dias', e.dias,
    'agendado_em', e.agendado_em,
    'cancelado_em', e.cancelado_em,
    'excluir_em', e.agendado_em + make_interval(days => e.dias),
    'excluido_em', e.excluido_em,
    'agora', now())
  from public.exclusoes_agendadas e
  where e.concurso = p_concurso;
$$;

create or replace function public.estado_exclusao(p_concurso text)
returns json
language sql stable security definer set search_path = public
as $$ select public.exclusao_estado_json(p_concurso); $$;

create or replace function public.agendar_exclusao(p_concurso text)
returns json
language plpgsql volatile security definer set search_path = public
as $$
begin
  update public.exclusoes_agendadas
     set agendado_em = now(), cancelado_em = null, atualizado_em = now()
   where concurso = p_concurso and agendado_em is null and excluido_em is null;
  if found then
    insert into public.exclusoes_agendadas_log (concurso, acao) values (p_concurso, 'agendou');
  end if;
  return public.exclusao_estado_json(p_concurso);
end;
$$;

create or replace function public.cancelar_exclusao(p_concurso text)
returns json
language plpgsql volatile security definer set search_path = public
as $$
begin
  update public.exclusoes_agendadas
     set agendado_em = null, cancelado_em = now(), atualizado_em = now()
   where concurso = p_concurso and agendado_em is not null and excluido_em is null
     and now() < agendado_em + make_interval(days => dias);
  if found then
    insert into public.exclusoes_agendadas_log (concurso, acao) values (p_concurso, 'cancelou');
  end if;
  return public.exclusao_estado_json(p_concurso);
end;
$$;

-- chamada pelo workflow depois de apagar os arquivos do repositório
create or replace function public.marcar_excluido(p_concurso text)
returns json
language plpgsql volatile security definer set search_path = public
as $$
begin
  update public.exclusoes_agendadas
     set excluido_em = now(), atualizado_em = now()
   where concurso = p_concurso and excluido_em is null and agendado_em is not null
     and now() >= agendado_em + make_interval(days => dias);
  if found then
    insert into public.exclusoes_agendadas_log (concurso, acao) values (p_concurso, 'excluiu');
  end if;
  return public.exclusao_estado_json(p_concurso);
end;
$$;

revoke all on function public.exclusao_estado_json(text) from public, anon, authenticated;
revoke all on function public.estado_exclusao(text), public.agendar_exclusao(text),
                       public.cancelar_exclusao(text), public.marcar_excluido(text) from public;
grant execute on function public.estado_exclusao(text), public.agendar_exclusao(text),
                          public.cancelar_exclusao(text), public.marcar_excluido(text) to anon, authenticated;
