# Plantilla LEAN generada por tradelab.lean_bridge (los valores se sustituyen).
from AlgorithmImports import *


class MaCross(QCAlgorithm):
    def Initialize(self):
        self.SetStartDate(2020, 1, 1)
        self.SetCash(100000)
        self.symbol = self.AddEquity("__SYMBOL__", Resolution.Daily).Symbol
        self.fast = self.SMA(self.symbol, __FAST__, Resolution.Daily)
        self.slow = self.SMA(self.symbol, __SLOW__, Resolution.Daily)
        self.SetWarmUp(__SLOW__)

    def OnData(self, data):
        if self.IsWarmingUp or not self.slow.IsReady:
            return
        if self.fast.Current.Value > self.slow.Current.Value:
            self.SetHoldings(self.symbol, 1.0)
        else:
            self.Liquidate(self.symbol)
