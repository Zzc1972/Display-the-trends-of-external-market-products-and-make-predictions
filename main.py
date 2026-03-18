"""主程序：通过 JQData SDK 获取外盘品种数据并展示趋势、期限结构与预测。"""

import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from jqdatasdk import *

from config import DEFAULT_SYMBOLS, ACCOUNT, PASSWORD, START_DATE, END_DATE


OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")


def ensure_output_dir() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def to_dataframe(raw: dict) -> pd.DataFrame:
    """将 JoinQuant API 的返回结果转换为 pandas.DataFrame。"""

    # JoinQuant 返回的数据通常在 raw["data"]["price"] 中
    price_data = raw.get("data", {}).get("price")
    if price_data is None:
        raise ValueError("接口返回的数据格式不符合预期，请检查 token/代码/接口文档")

    df = pd.DataFrame(price_data)
    # 如果有 date 字段，转换为 datetime
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
        df = df.set_index("date")
    return df


def plot_price(df: pd.DataFrame, symbol: str) -> str:
    """生成价格走势图并保存成图片。"""

    out_path = os.path.join(OUTPUT_DIR, f"{symbol}_close.png")
    plt.figure(figsize=(10, 5))
    if "close" in df.columns:
        df["close"].plot(title=f"{symbol} 收盘价走势")
    else:
        df.iloc[:, 0].plot(title=f"{symbol} 价格走势")
    plt.xlabel("日期")
    plt.ylabel("价格")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
    return out_path


def forecast_price(df: pd.DataFrame, symbol: str, days_ahead: int = 10) -> pd.DataFrame:
    """基于简单线性回归进行时间序列预测（仅演示用途）。"""

    if "close" not in df.columns:
        raise ValueError("预测需要包含 close 字段的数据")

    # 使用日期序列作为特征
    df2 = df.copy().dropna(subset=["close"])
    df2 = df2.reset_index()  # 将索引转为列
    
    # 确定日期列的名称
    date_col = "date" if "date" in df2.columns else df2.columns[0]
    df2["ts"] = pd.to_datetime(df2[date_col]).astype("int64") // 10**9

    X = df2[["ts"]].values
    y = df2["close"].values
    model = LinearRegression()
    model.fit(X, y)

    last_ts = df2["ts"].iloc[-1]
    future_ts = [last_ts + 86400 * (i + 1) for i in range(days_ahead)]
    preds = model.predict(pd.DataFrame({"ts": future_ts}))

    future_dates = [datetime.utcfromtimestamp(ts) for ts in future_ts]
    out_df = pd.DataFrame({"date": future_dates, "predicted_close": preds})
    out_df = out_df.set_index("date")

    out_path = os.path.join(OUTPUT_DIR, f"{symbol}_forecast.csv")
    out_df.to_csv(out_path)
    return out_df


def get_latest_price_info(symbol: str, df: pd.DataFrame) -> dict:
    """获取品种的最新价格和基本信息。"""
    # 找出最后一个有效数据行（非NaN）
    valid_df = df.dropna(subset=["close"])
    if len(valid_df) == 0:
        return {
            "symbol": symbol,
            "date": "No valid data",
            "open": "N/A",
            "high": "N/A",
            "low": "N/A",
            "close": "N/A",
            "volume": "N/A",
        }
    
    latest = valid_df.iloc[-1]
    return {
        "symbol": symbol,
        "date": valid_df.index[-1],
        "open": latest.get("open", "N/A"),
        "high": latest.get("high", "N/A"),
        "low": latest.get("low", "N/A"),
        "close": latest.get("close", "N/A"),
        "volume": latest.get("volume", "N/A"),
    }


def get_term_structure(base_symbol: str) -> dict:
    """获取期限结构（不同月份合约的价格）。"""
    # 根据基础代码确定可用的合约月份
    term_data = {}
    
    if "XINE" in base_symbol:  # 原油合约
        months = ["2503", "2504", "2505", "2506", "2507"]
        exchange = ".XINE"
    elif "XSGE" in base_symbol:  # 黄金合约
        months = ["2503", "2504", "2505", "2506", "2507"]
        exchange = ".XSGE"
    else:
        return term_data
    
    symbol_prefix = base_symbol.split(".")[0][:2]  # 提取 SC/AU 等前缀
    
    for month in months:
        contract = f"{symbol_prefix}{month}{exchange}"
        try:
            df = get_price(
                contract,
                start_date=START_DATE,
                end_date=END_DATE,
                frequency="1d"
            )
            if df is not None and len(df) > 0:
                term_data[contract] = df["close"].iloc[-1]
        except Exception:
            pass
    
    return term_data


def display_summary(symbol: str, df: pd.DataFrame) -> None:
    """展示品种的完整信息汇总。"""
    print("\n" + "=" * 80)
    print("Commodity: {}".format(symbol))
    print("=" * 80)
    
    # 最新价格
    latest_info = get_latest_price_info(symbol, df)
    print("\n[Latest Price]")
    print("  Date: {}".format(latest_info['date']))
    if latest_info['open'] != "N/A":
        print("  Open: {:.2f}".format(latest_info['open']))
    if latest_info['high'] != "N/A":
        print("  High: {:.2f}".format(latest_info['high']))
    if latest_info['low'] != "N/A":
        print("  Low: {:.2f}".format(latest_info['low']))
    if latest_info['close'] != "N/A":
        print("  Close: {:.2f}".format(latest_info['close']))
    if latest_info['volume'] != "N/A":
        print("  Volume: {:.0f}".format(latest_info['volume']))
    
    # 增减仓（通过成交量变化计算）
    if len(df) >= 2:
        vol_change = df["volume"].iloc[-1] - df["volume"].iloc[-2]
        vol_change_pct = (vol_change / df["volume"].iloc[-2] * 100) if df["volume"].iloc[-2] != 0 else 0
        print("\n[Volume Change - Proxy for Position Change]")
        print("  Change: {:+.0f} ({:+.2f}%)".format(vol_change, vol_change_pct))
    
    # 期限结构
    term_structure = get_term_structure(symbol)
    if term_structure:
        print("\n[Term Structure (Near-term Contract Prices)]")
        for contract, price in sorted(term_structure.items()):
            print("  {}: {:.2f}".format(contract, price))
    
    # 合约信息提示
    print("\n[Contract Info]")
    if "XINE" in symbol:
        print("  Exchange: Shanghai International Energy Exchange")
        print("  Commodity: Domestic Crude Oil Futures")
        print("  Multiplier: 1000 barrels/lot")
        print("  Min. Price Movement: 0.1 yuan/barrel")
    elif "XSGE" in symbol:
        print("  Exchange: Shanghai Futures Exchange")
        print("  Commodity: Gold Futures")
        print("  Multiplier: 1000 grams/lot")
        print("  Min. Price Movement: 0.05 yuan/gram")


def run(symbols: list[str]) -> None:
    ensure_output_dir()
    
    # 登录 JQData
    print("正在登录 JQData...")
    auth(ACCOUNT, PASSWORD)
    print("登录成功！\n")

    for symbol in symbols:
        print(f"正在获取 {symbol} 历史行情...")
        try:
            df = get_price(
                symbol,
                start_date=START_DATE,
                end_date=END_DATE,
                frequency="1d"
            )
            
            if df is None or len(df) == 0:
                print(f"  警告：未获取到 {symbol} 的数据")
                continue
                
            print(f"  成功获取 {len(df)} 条数据")
            
            csv_path = os.path.join(OUTPUT_DIR, f"{symbol}_raw.csv")
            df.to_csv(csv_path)
            print(f"  已保存原始数据：{csv_path}")

            pic_path = plot_price(df, symbol)
            print(f"  已保存走势图：{pic_path}")

            forecast_df = forecast_price(df, symbol, days_ahead=10)
            print(f"  已保存预测结果：{os.path.join(OUTPUT_DIR, f'{symbol}_forecast.csv')}")
            
            # 显示完整信息汇总
            display_summary(symbol, df)
            
        except Exception as e:
            print(f"  错误获取 {symbol}：{str(e)}\n")


if __name__ == "__main__":
    run(DEFAULT_SYMBOLS)
