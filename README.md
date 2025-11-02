````markdown
# 🏏 PitchMaster

**PitchMaster** is a dynamic cricket team selection system that uses data-driven algorithms to generate an **optimal team of 11 players** based on user-defined preferences and performance metrics.  

Developed by  
**Aksshatt Bariar**, **Ishaan Pandey**, **Mayank Dev Bharwal**, and **Zain Ahmad Malik**  
📅 *April 2024*

---

## 🎯 Project Goal

PitchMaster aims to **automate the process of cricket team selection** using objective, data-based methods.  
It evaluates players across multiple performance metrics and leverages **decision trees** and **comparison algorithms** to select the best possible team for various formats — T20, ODI, and Test.

---

## ⚙️ Features

- 🧮 **Automated Selection** — Generate an optimal 11-player team based on skill and consistency thresholds.  
- ⚖️ **User Preferences** — Customize team balance (batting strength, bowling depth, fielding agility, etc.).  
- 🌳 **Decision Tree Algorithm** — Intelligent tree traversal for efficient player evaluation.  
- 📊 **Data Visualization** — View player statistics through clear, interactive bar charts.  
- 🎵 **Enhanced GUI** — Intuitive interface with logo and background music (built using CustomTkinter and Pygame).

---

## 🧠 Core Components

| Module | Description |
|:-------|:-------------|
| **Main.py** | Handles GUI and user interactions. |
| **Backend.py** | Contains decision tree logic and computation algorithms. |
| **Player.py** | Defines the `Player` class and methods for loading and visualizing player data. |
| **Tree.py** | Implements the decision tree data structure. |

---

## 🗃️ Datasets Used

1. **Batter_data.csv** – Contains batting stats (e.g., average, strike rate, 100s, 50s).  
2. **Bowling_data.csv** – Contains bowling stats (e.g., overs, average, strike rate, wickets).  
3. **Fielding_data.csv** – Contains fielding stats (e.g., catches, stumpings).  

📊 Source: [Kaggle – ICC Cricket Data](https://www.kaggle.com/datasets/mahendran1/icc-cricket/data)

---

## 🧩 Key Algorithms

### Skill Formulas
```text
Batter Skill = 0.4262×Ave + 0.2566×Inns + 0.1510×SR + 0.0787×100s + 0.0556×50s − 0.0328×0s
Bowler Skill = 0.4174×Overs + 0.2634×Inns + 0.1602×SR + 0.0975×Ave + 0.0615×Wkts
Fielding Skill = 0.2×Ct + 0.2×St + 0.2×CtWk + 0.2×CtFi
````

### Consistency Formulas

```text
Batter Consistency = ((0.0787×100s + 0.0556×50s) / (0.0328×0s)) × (Ave / SR)
Bowler Consistency = ((0.0615×Wkts) / (Inns×0.2634×6)) × ((Ave×0.0975) / (SR×0.1602))
Fielding Consistency = ((0.2×CtWk + 0.2×CtFi) / (0.2×Inns))
```

These equations ensure that the highest-ranked players correspond closely to real-world performance levels.

---

## 💻 Python Libraries Used

* `customtkinter` — GUI framework
* `matplotlib.pyplot` — Visualization of player statistics
* `numpy` — Percentile and numerical computations
* `pygame` — Background music for the GUI
* `PIL` — GUI logo and image handling
* `tkinter` — Prerequisite for CustomTkinter

---

## 🖥️ User Interface

* Start screen → Menu with 3 player categories: **Batters**, **Bowlers**, **Fielders**
* Each has dropdowns for **Skill**, **Consistency**, and **Number of Players**
* Input validation ensures total players = 11
* Output: list of selected players with an option to **view detailed stats**

---

## 🔍 Example Workflow

1. Launch the application with:

   ```bash
   python main.py
   ```
2. Select desired skill/consistency levels for each player type
3. Click **Generate Team**
4. View the optimized list of 11 players
5. Click **Show Stats** to visualize player performance

---

## 🧭 Limitations & Future Work

* Currently supports static datasets for the T20 format only
* Compatibility analysis between players not implemented
* Future goals include:

  * Dynamic thresholds and longevity metrics
  * Player relationship mapping for team chemistry
  * User feedback-based learning system
  * Integration with Plotly for advanced data visualization

---

## 📚 References

Includes research and data sources such as:

* *Performance Evaluation of International Cricketers Using AI* (Procedia CS, 2022)
* *Data Analytics in Cricket* (Springer, 2019)
* *Money-Balling Cricket* (Towards Data Science, 2020)
* *HCL Technologies: Data-Driven Future of Cricket* (2020)
* *Royalty Free Music – OnSound & Chosic*
* *DALL·E Image Generation – OpenAI (2024)*

---

## 🏁 License

This project uses **CC BY 3.0** license for media elements and freely available datasets from Kaggle.
All code is open-source and can be used for **educational and research purposes**.

```