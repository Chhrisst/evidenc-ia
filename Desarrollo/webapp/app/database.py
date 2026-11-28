import os
import time
import datetime
import bcrypt
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Text, text
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    db_path = os.getenv("DATABASE_PATH", os.path.join(".", "data", "app_data.db"))
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    db_clean_path = os.path.abspath(db_path).replace("\\", "/")
    DATABASE_URL = f"sqlite:///{db_clean_path}"

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args["check_same_thread"] = False

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    username = Column(String(50), unique=True, index=True, nullable=True)
    email = Column(String(150), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    plan = Column(String(20), default="free") # "free", "premium", "admin"
    tokens_restantes = Column(Integer, default=50000) # Cuota de tokens
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    historial = relationship("AnalisisHistory", back_populates="usuario")

class AnalisisHistory(Base):
    __tablename__ = "analisis_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    tema = Column(String(255))
    cant_archivos = Column(Integer)
    tokens_consumidos = Column(Integer)
    doc_id = Column(String(100), index=True, nullable=True)
    archivos_json = Column(Text, default="[]")
    articulos_json = Column(Text, default="[]")
    resumen_ia = Column(Text, default="")
    fecha = Column(DateTime, default=datetime.datetime.utcnow)

    usuario = relationship("User", back_populates="historial")

def _hash_initial_password(password: str) -> str:
    pwd_bytes = password.encode('utf-8')[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')

def seed_admin_users(db):
    admins = [
        {
            "nombre": "ChristianB",
            "username": "ChristianB",
            "email": "christianb@admin.local",
            "password": "@Cbj2004.com",
            "plan": "admin",
            "tokens": 999999999
        },
        {
            "nombre": "UgoY",
            "username": "UgoY",
            "email": "ugoy@admin.local",
            "password": "ug0*2021",
            "plan": "admin",
            "tokens": 999999999
        }
    ]

    for adm in admins:
        existing = db.query(User).filter(
            (User.username == adm["username"]) | 
            (User.email == adm["email"]) | 
            (User.nombre == adm["nombre"])
        ).first()

        if not existing:
            new_adm = User(
                nombre=adm["nombre"],
                username=adm["username"],
                email=adm["email"],
                password_hash=_hash_initial_password(adm["password"]),
                plan=adm["plan"],
                tokens_restantes=adm["tokens"]
            )
            db.add(new_adm)
        else:
            existing.plan = "admin"
            existing.username = adm["username"]
            if existing.tokens_restantes < 100000000:
                existing.tokens_restantes = adm["tokens"]
    
    db.commit()

def run_migrations(eng):
    # Asegurar que las columnas nuevas existan tanto en SQLite como en PostgreSQL
    from sqlalchemy import inspect
    try:
        inspector = inspect(eng)
        
        # 1. Migración para tabla 'users'
        if inspector.has_table("users"):
            existing_user_cols = [c["name"] for c in inspector.get_columns("users")]
            if "username" not in existing_user_cols:
                with eng.connect() as conn:
                    conn.execute(text("ALTER TABLE users ADD COLUMN username VARCHAR(50);"))
                    conn.commit()
                    
        # 2. Migración para tabla 'analisis_history'
        if inspector.has_table("analisis_history"):
            existing_history_cols = [c["name"] for c in inspector.get_columns("analisis_history")]
            history_cols = [
                ("doc_id", "VARCHAR(100)"),
                ("archivos_json", "TEXT DEFAULT '[]'"),
                ("articulos_json", "TEXT DEFAULT '[]'"),
                ("resumen_ia", "TEXT DEFAULT ''")
            ]
            with eng.connect() as conn:
                for col, col_type in history_cols:
                    if col not in existing_history_cols:
                        conn.execute(text(f"ALTER TABLE analisis_history ADD COLUMN {col} {col_type};"))
                        conn.commit()
    except Exception as e:
        print(f"Aviso en migración de columnas: {e}")

def init_db():
    retries = 15
    while retries > 0:
        try:
            Base.metadata.create_all(bind=engine)
            run_migrations(engine)
            db = SessionLocal()
            try:
                seed_admin_users(db)
            finally:
                db.close()
            print("Base de datos conectada e inicializada correctamente.")
            break
        except Exception as e:
            retries -= 1
            if retries == 0:
                raise e
            print(f"Esperando a la base de datos... ({retries} reintentos restantes). Error: {e}")
            time.sleep(2)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
