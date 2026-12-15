from pathlib import Path

base = Path("/data6/Users/jalmond/BDTOutput/Run2UltraLegacy_v3/runIDBDT_HNtypeIMulti")

jobs = [
    ("2016", "Version11", "FakeBkg", 1, 1, 2000, "1.0", 4, "0.1", "0.8", 200),
    ("2016", "Version11", "FakeBkg", 3, 1, 2000, "0.5", 3, "0.1", "0.6", 100),
    ("2016", "Version11", "ConvBkg", 1, 1, 1500, "0.5", 3, "0.05", "0.6", 200),
    ("2016", "Version11", "ConvBkg", 3, 1, 2000, "1.0", 2, "0.1", "0.6", 200),
    ("2016", "Version11", "CFBkg",   1, 2, 1500, "0.5", 5, "0.05", "0.8", 200),
    ("2016", "Version11", "CFBkg",   3, 2, 1000, "1.0", 4, "0.05", "0.6", 200),
    ("2017", "Version11", "FakeBkg", 1, 1, 2000, "1.0", 4, "0.1", "0.6", 100),
    ("2017", "Version11", "FakeBkg", 3, 1, 1500, "1.0", 4, "0.1", "0.6", 100),
    ("2017", "Version10", "ConvBkg", 1, 1,  500, "0.5", 4, "0.1", "0.6", 100),
    ("2017", "Version11", "ConvBkg", 3, 1,  500, "2.5", 4, "0.1", "0.6", 100),
    ("2017", "Version10", "CFBkg",   1, 1, 1000, "1.0", 5, "0.1", "0.6", 100),
    ("2017", "Version10", "CFBkg",   3, 1,  500, "0.5", 5, "0.1", "0.6", 100),

    ("2018", "Version11", "FakeBkg", 1, 1, 2000, "0.5", 5, "0.05", "0.8", 200),
    ("2018", "Version11", "FakeBkg", 3, 1, 2000, "1.0", 5, "0.05", "0.8", 200),
    ("2018", "Version11", "ConvBkg", 1, 1, 1000, "0.5", 4, "0.05", "0.6", 200),
    ("2018", "Version11", "ConvBkg", 3, 1, 1000, "0.5", 4, "0.05", "0.6", 200),
    ("2018", "Version11", "CFBkg",   1, 2, 1000, "0.5", 5, "0.05", "0.8", 200),
    ("2018", "Version11", "CFBkg",   3, 2, 1000, "0.5", 5, "0.05", "0.6", 200),
]

missing = []
for era, version, bkg, signal_mode, var_mode, ntrees, min_node, depth, rate, bagged, seed in jobs:
    filename = (
        f"Job_out_output_BDTG_{bkg}_SignalMode_{signal_mode}_{var_mode}_EE"
        f"__NTrees_{ntrees}__NormMode_EqualNumEvents"
        f"__MinNodeSize_{min_node}__MaxDepth_{depth}__NCut_200"
        f"__BoostLearningRate_{rate}__BaggedFrac_{bagged}"
        f"_Seed_{seed}_EtaBin_-1.log"
    )
    path = base / version / era / "Logs" / filename

    if path.is_file():
        print(f"OK      {path}")
    else:
        print(f"MISSING {path}")
        missing.append(path)

print(f"\nChecked {len(jobs)} paths; {len(missing)} missing.")
