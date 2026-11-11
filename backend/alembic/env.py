import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool, MetaData
from alembic import context
from dotenv import load_dotenv



# 1. Carrega variáveis de ambiente do .env da pasta backend ou da raiz
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))

# 2. Adiciona o diretório backend ao sys.path para importar os módulos da app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# 3. Configuração de logs do Alembic
config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 4. Injeção dinâmica da DATABASE_URL
database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise ValueError(
        "DATABASE_URL não foi encontrada. Certifique-se de que o arquivo .env existe e possui a variável."
    )

# Compatibilidade com prefixo do Supabase caso use postgres://
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

config.set_main_option("sqlalchemy.url", database_url)

# 5. Metadados dos modelos SQLAlchemy
try:
    from app.database import Base
    import app.models  # Garante carregamento das tabelas se existirem
    target_metadata = Base.metadata
except (ImportError, AttributeError):
    # Se app.database/app.models ainda não existirem, usa um MetaData genérico
    target_metadata = MetaData()


def run_migrations_offline() -> None:
    """Executa migrações no modo 'offline'."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Executa migrações no modo 'online'."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()