from django.db.models import Count, Sum, F, FloatField, ExpressionWrapper, Q
from django.db.models.functions import Coalesce
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Match, Delivery

@api_view(['GET'])
def matchesperyear(request):
    matches_per_season = Match.objects.values('season')
    matches_per_season = matches_per_season.annotate(matches=Count('id'))
    matches_per_season = matches_per_season.order_by('season')
    output = []
    for item in matches_per_season:
        output.append({
            'season': item['season'],
            'matches': item['matches']
        })
    return Response(output)

@api_view(['GET'])
def teamwinsbyyear(request):
    teams_by_win = Match.objects.values('season', 'winner')
    teams_by_win = teams_by_win.annotate(wins=Count('id'))
    teams_by_win = teams_by_win.order_by('season')
    output = []
    for item in teams_by_win:
        team = item['winner'] or 'Not found'
        output.append({'season': item['season'], 'team': team, 'wins': item['wins']})
    return Response(output)

@api_view(['GET'])
def extrarunsperteam(request, year):
    total_deliveries = Delivery.objects.filter(match_id__season=year).values('bowling_team')
    total_deliveries = total_deliveries.annotate(extra_runs=Coalesce(Sum('extra_runs'), 0))
    total_deliveries = total_deliveries.order_by('-extra_runs')
    output = []
    for d in total_deliveries:
        output.append({
            'team': d['bowling_team'],
            'extra_runs': d['extra_runs']
        })
        
    return Response(output)

@api_view(['GET'])
def topeconomicalbowlers(request, year):
    top_n = int(request.GET.get('top', 10))
    total_sup_deliveries = Delivery.objects.filter(match_id__season=year, is_super_over=0)

    total_runs_sum = total_sup_deliveries.values('bowler').annotate(
        runs_conceded=Coalesce(Sum('total_runs'), 0),
        balls=Count('id'),
    ).filter(balls__gt=0)

    runs_conceded = total_runs_sum.annotate(
        economy=ExpressionWrapper(F('runs_conceded') * 6.0 / F('balls'), output_field=FloatField())
    ).order_by('economy')[:top_n]
    
    output = []

    for r in runs_conceded:
        item = {
            'bowler': r['bowler'],
            'runs_conceded': r['runs_conceded'],
            'balls': r['balls'],
            'economy': round(r['economy'], 3)
        }
        output.append(item)
        
    return Response(output)

@api_view(['GET'])
def matchesplayedvswon(request, year):
    matches_by_year = Match.objects.filter(season=year)
    teams_played = {}
    for item in matches_by_year:
        teams_played[item.team1] = teams_played.get(item.team1, 0) + 1
        teams_played[item.team2] = teams_played.get(item.team2, 0) + 1

    total_winner = matches_by_year.values('winner').annotate(wins=Count('id'))

    teams_won = {}

    for item in total_winner:
        if item['winner']:
            teams_won[item['winner']] = item['wins']

    teams = sorted(set(list(teams_played.keys()) + list(teams_won.keys())))

    output = []

    for t in teams:
        output.append({
            'team': t,
            'played': teams_played.get(t, 0),
            'won': teams_won.get(t, 0),
        })
    return Response(output)