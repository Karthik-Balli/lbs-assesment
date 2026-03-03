import random
import time
from concurrent.futures import ThreadPoolExecutor

from app.services.leaderboard_service import LeaderboardService

def generate_users(n):
    return [f"user_{i}" for i in range(n)]

def simulate_sequential(lb, users, num_events):

    for _ in range(num_events):
        user = random.choice(users)
        delta = random.randint(-100, 200)
        lb.update_score(user, delta)

def simulate_concurrent(lb, users, workers=10, updates_per_worker=1000):

    def worker():
        for _ in range(updates_per_worker):
            user = random.choice(users)
            delta = random.randint(-50, 100)
            lb.update_score(user, delta)

    with ThreadPoolExecutor(max_workers=workers) as executor:
        for _ in range(workers):
            executor.submit(worker)

def verify(lb):

    all_players = [
        (user, score)
        for user, score in lb.score_map.items()
    ]

    expected = sorted(
        all_players,
        key=lambda x: (-x[1], x[0])
    )

    top_10_expected = expected[:10]
    top_10_treap = lb.get_top_k(10)

    print("\nTop 10 (Treap):")
    print(top_10_treap)

    print("\nTop 10 (Expected):")
    print(top_10_expected)

    assert top_10_expected == top_10_treap

    print("\n✅ Verification Passed!")

if __name__ == "__main__":

    lb = LeaderboardService()

    users = generate_users(1000)

    print("Starting sequential simulation...")
    start = time.time()
    simulate_sequential(lb, users, 10000)
    end = time.time()
    print(f"Sequential updates completed in {end - start:.4f} seconds")

    print("\nStarting concurrent simulation...")
    start = time.time()
    simulate_concurrent(lb, users)
    end = time.time()
    print(f"Concurrent updates completed in {end - start:.4f} seconds")

    verify(lb)

