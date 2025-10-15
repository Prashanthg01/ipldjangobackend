import os
import django
import pandas as pd

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "iplproj.settings")
django.setup()

from iplapp.models import Match, Delivery


def load_matches_data():
    matches_df = pd.read_csv("data/matches.csv")

    matches = []
    for _, row in matches_df.iterrows():
        matches.append(Match(
            id=row['id'],
            season=row['season'],
            city=row.get('city'),
            date=row['date'],
            team1=row['team1'],
            team2=row['team2'],
            toss_winner=row['toss_winner'],
            toss_decision=row['toss_decision'],
            result=row['result'],
            dl_applied=row['dl_applied'],
            winner=row.get('winner'),
            win_by_runs=row['win_by_runs'],
            win_by_wickets=row['win_by_wickets'],
            player_of_match=row.get('player_of_match'),
            venue=row['venue'],
            umpire1=row.get('umpire1'),
            umpire2=row.get('umpire2'),
            umpire3=row.get('umpire3'),
        ))
    Match.objects.bulk_create(matches, ignore_conflicts=True)
    print(f"matches loaded")


def load_deliveries_data():
    deliveries_df = pd.read_csv("data/deliveries.csv")

    deliveries = []
    for _, row in deliveries_df.iterrows():
        match_id = Match.objects.get(id=row['match_id'])
        deliveries.append(Delivery(
            match_id=match_id,
            inning=row['inning'],
            batting_team=row['batting_team'],
            bowling_team=row['bowling_team'],
            over=row['over'],
            ball=row['ball'],
            batsman=row['batsman'],
            non_striker=row['non_striker'],
            bowler=row['bowler'],
            is_super_over=bool(row['is_super_over']),
            wide_runs=row['wide_runs'],
            bye_runs=row['bye_runs'],
            legbye_runs=row['legbye_runs'],
            noball_runs=row['noball_runs'],
            penalty_runs=row['penalty_runs'],
            batsman_runs=row['batsman_runs'],
            extra_runs=row['extra_runs'],
            total_runs=row['total_runs'],
            player_dismissed=row.get('player_dismissed'),
            dismissal_kind=row.get('dismissal_kind'),
            fielder=row.get('fielder')
        ))

    Delivery.objects.bulk_create(deliveries, ignore_conflicts=True)
    print(f"deliveries loaded")


def main():
    load_matches_data()
    load_deliveries_data()
    print("completed")


if __name__ == "__main__":
    main()