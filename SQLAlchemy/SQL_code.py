from sqlalchemy import Column, Integer, String, create_engine, select, insert, update, delete
from sqlalchemy.orm import declarative_base, sessionmaker

# Database connection
engine = create_engine(
    "mssql+pyodbc://ATMECSINLT-1507\\SQLEXPRESS/MyDatabase?"
    "driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes",
    echo=True  # logs SQL queries
)

Base = declarative_base()
Session = sessionmaker(bind=engine, future=True)


# Model
class User(Base):
    __tablename__ = "user_role"

    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    role = Column(String(50), nullable=False)


# Create table
Base.metadata.create_all(engine)


# CREATE
def create_user(name: str, email: str, role: str):
    stmt = insert(User).values(name=name, email=email, role=role)

    with Session() as session:
        session.execute(stmt)
        session.commit()

    print("User created!")


# READ
def get_all_users():
    stmt = select(User)

    with Session() as session:
        result = session.scalars(stmt).all()

    return result


def get_user_by_email(email: str):
    stmt = select(User).where(User.email == email)

    with Session() as session:
        result = session.execute(stmt).scalar_one_or_none()

    return result


# UPDATE
def update_user_role(email: str, new_role: str):
    stmt = (
        update(User)
        .where(User.email == email)
        .values(role=new_role)
    )

    with Session() as session:
        result = session.execute(stmt)
        session.commit()

    print(f"Rows updated: {result.rowcount}")


# DELETE
def delete_user(email: str):
    stmt = delete(User).where(User.email == email)

    with Session() as session:
        result = session.execute(stmt)
        session.commit()


    print(f"Rows deleted: {result.rowcount}")


# DEMO USAGE
if __name__ == "__main__":
    # CREATE
    create_user("Alice", "alice@example.com", "admin")
    create_user("Bob", "bob@example.com", "user")

    # READ
    print("\nAll Users:")
    users = get_all_users()
    for user in users:
        print(user.id, user.name, user.email, user.role)

    print("\nGet single user:")
    user = get_user_by_email("alice@example.com")
    if user:
        print(user.name, user.role)

    # UPDATE
    update_user_role("bob@example.com", "manager")

    # READ AFTER UPDATE
    print("\nAfter update:")
    user = get_user_by_email("bob@example.com")
    if user:
        print(user.name, user.role)

    # DELETE
    delete_user("alice@example.com")

    # FINAL STATE
    print("\nFinal users:")
    users = get_all_users()
    for user in users:
        print(user.name, user.email)