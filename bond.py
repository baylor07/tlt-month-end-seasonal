import pandas as pd
import pandas_market_calendars as mcal

BONDS = "TLT"
CASH = "BIL"

BUY_N = 4
COVER_N = 7

NYSE = mcal.get_calendar("NYSE")


def trading_days(date):
    start = date.to_period("M").start_time
    end = date.to_period("M").end_time
    return NYSE.valid_days(start, end).tz_localize(None)


def signal(date):
    date = pd.Timestamp(date).normalize()
    days = trading_days(date)
    past = days[days <= date]

    if len(past) == 0:
        return signal(date.to_period("M").start_time - pd.Timedelta(days=1))

    from_start = len(past)
    from_end = len(days) - from_start

    if 1 <= from_end < BUY_N:
        return {BONDS: 1.0}

    if from_end == 0 or from_start < COVER_N:
        return {BONDS: -1.0, CASH: 1.0}

    return {CASH: 1.0}


def main():
    today = pd.Timestamp.today().normalize()
    target = signal(today)
    print(f"As of {today.date()}")
    for ticker, weight in target.items():
        print(f"{ticker}: {weight:.0%}")


if __name__ == "__main__":
    main()
