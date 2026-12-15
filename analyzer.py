import csv
import sys
from pathlib import Path


def analyze_trades(csv_path: str) -> dict:
    trades = []
    with open(csv_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            pnl = float(row["pnl"])
            trades.append(pnl)

    if not trades:
        raise ValueError("No trades found in the CSV file.")

    total_trades = len(trades)
    wins = [t for t in trades if t > 0]
    losses = [t for t in trades if t < 0]

    net_profit = sum(trades)
    win_rate = (len(wins) / total_trades) * 100
    avg_win = sum(wins) / len(wins) if wins else 0.0
    avg_loss = abs(sum(losses) / len(losses)) if losses else 0.0
    risk_reward = (avg_win / avg_loss) if avg_loss > 0 else float("inf")

    peak = 0.0
    cumulative = 0.0
    max_drawdown = 0.0
    for pnl in trades:
        cumulative += pnl
        if cumulative > peak:
            peak = cumulative
        drawdown = peak - cumulative
        if drawdown > max_drawdown:
            max_drawdown = drawdown

    return {
        "total_trades": total_trades,
        "wins": len(wins),
        "losses": len(losses),
        "win_rate": round(win_rate, 2),
        "net_profit": round(net_profit, 2),
        "avg_win": round(avg_win, 2),
        "avg_loss": round(avg_loss, 2),
        "risk_reward": round(risk_reward, 2),
        "max_drawdown": round(max_drawdown, 2),
    }


def main():
    file_path = sys.argv[1] if len(sys.argv) > 1 else "sample_trades.csv"
    if not Path(file_path).exists():
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)

    metrics = analyze_trades(file_path)
    print("=== Trade Risk & Performance Report ===")
    for key, value in metrics.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()

