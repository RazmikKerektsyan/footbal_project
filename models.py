from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, mapped_column, Mapped

Base = declarative_base()

class Team(Base):
    __tablename__ = 'teams'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    city: Mapped[str] = mapped_column(String(50))

    players = relationship("Player", back_populates="team")
    founded: Mapped[int | None] = mapped_column(Integer, nullable=True)

class Player(Base):
    __tablename__ = 'players'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    team_id: Mapped[int] = mapped_column(ForeignKey('teams.id'), nullable=False)

    team = relationship("Team", back_populates="players")
    position: Mapped[str | None] = mapped_column(String(20), nullable=True)
    number: Mapped[int | None] = mapped_column(Integer, nullable=True)
