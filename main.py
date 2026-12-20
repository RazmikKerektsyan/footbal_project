
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Team, Player


def seed(session):
    teams = session.scalars(select(Team)).all()

    if teams:
        print("მონაცემები უკვე არსებობს!")
        return

    team1 = Team(name="დინამო თბილისი", city="თბილისი")
    team2 = Team(name="ტორპედო ქუთაისი", city="ქუთაისი")
    team3 = Team(name="დინამო ბათუმი", city="ბათუმი")

    player1 = Player(full_name="გიორგი ბერიძე", team=team1)
    player2 = Player(full_name="ლუკა მაისურაძე", team=team1)

    player3 = Player(full_name="ნიკა კაპანაძე", team=team2)
    player4 = Player(full_name="საბა ლომიძე", team=team2)

    player5 = Player(full_name="დავით ხუციშვილი", team=team3)

    session.add_all([
        team1, team2, team3,
        player1, player2, player3, player4, player5
    ])

    session.commit()
    print("მონაცემები დაემატა!")


def fill(session):
    teams = session.scalars(select(Team)).all()

    for team in teams:
        if team.name == "დინამო თბილისი":
            team.founded = 1925
        elif team.name == "ტორპედო ქუთაისი":
            team.founded = 1946
        elif team.name == "დინამო ბათუმი":
            team.founded = 1923

    players = session.scalars(select(Player)).all()

    for player in players:
        if player.full_name == "გიორგი ბერიძე":
            player.number = 1
            player.position = "მეკარე"
        elif player.full_name == "ლუკა მაისურაძე":
            player.number = 9
            player.position = "თავდამსხმელი"
        elif player.full_name == "ნიკა კაპანაძე":
            player.number = 4
            player.position = "მცველი"
        elif player.full_name == "საბა ლომიძე":
            player.number = 8
            player.position = "ნახევარმცველი"
        elif player.full_name == "დავით ხუციშვილი":
            player.number = 10
            player.position = "თავდამსხმელი"

    session.commit()
    print("მონაცემები განახლდა!")


def print_report(session):
    teams = session.scalars(
        select(Team).order_by(Team.name)
    ).all()

    for team in teams:
        founded = team.founded if team.founded is not None else "?"
        print(f"{team.name} ({team.city}, {founded})")

        players = sorted(team.players, key=lambda p: p.full_name)

        for player in players:
            number = player.number if player.number is not None else "?"
            position = player.position if player.position is not None else "?"
            print(f"  #{number} {player.full_name} — {position}")


if __name__ == "__main__":
    with Session(engine) as session:
        seed(session)
        fill(session)
        print_report(session)
