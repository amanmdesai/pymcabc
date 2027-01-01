from __future__ import annotations

import matplotlib.pyplot as plt

import os, pathlib
import pandas as pd
import uproot


class PlotData:
    """
    class for plotting data
    """

    @staticmethod
    def plot(data, key):
        fig, ax = plt.subplots()
        ax.cla()
        ax.hist(data, bins=40, color=None)
        label = key.replace("_", " ")
        ax.set_xlabel(label)
        ax.set_ylabel("Events")
        plt.savefig(key + ".png")
        plt.close(fig)

    @staticmethod
    def file(filename="ABC_events.root"):
        if pathlib.PurePosixPath(filename).suffix == ".root":
            file = uproot.open(filename)
            tree = file["events"]
            branches = tree.arrays()
            for key in tree.keys():
                PlotData.plot(branches[key], key)
        elif pathlib.PurePosixPath(filename).suffix == ".csv":
            df = pd.read_csv(filename).drop(columns="Unnamed: 0", errors="ignore")
            for col in df.columns:
                PlotData.plot(df[col], col)
        else:
            raise ValueError("Input supported with .root or .csv extension only")
