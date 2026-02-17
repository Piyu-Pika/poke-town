# 🎮 Poke Town – My 2022 School Pokémon Engine

> A 500-line text-based Pokémon RPG I built in school — fully hand-written, no AI, no frameworks, just raw Python and curiosity.

---

## 🚀 The Story

In 2022, while I was still in school, I built this entire Pokémon-style game from scratch.

At that time:

* I had no AI assistance
* No architecture knowledge
* No clean code principles
* No design patterns

Just Python, logic, and obsession.

I genuinely believed I had built something revolutionary.
And honestly? For that stage of my journey — I had.

I showed this project in class multiple times.
It became my ultimate flex.
And everyone’s reaction was always:

> “You made THIS??”

That feeling built my developer identity.

---

## 🧠 What This Project Actually Contains

This is not just a simple script. It includes:

### ⚔️ Battle System

* Turn-based combat
* Type-based attack logic
* Randomized attack power
* Wild Pokémon encounters
* NPC trainer battles

### 💾 Persistence System

* Manual file-based save/load
* Player state stored in text files
* Inventory + Pokémon data restoration

### 🛒 Economy & Inventory

* Shop system
* Money rewards
* Potion + Pokéball mechanics
* Catch logic
* Inventory tracking

### 🏥 Pokémon Center

* Health-based healing
* Conditional logic for recovery

### 🎒 Team Management

* Active Pokémon switching
* Extra Pokémon storage
* Team limit enforcement (max 6)

All of this — written manually in a single file.

---

## 🛠 Tech Stack

* Python (standard library only)
* `random`
* `os`
* `time`

No frameworks.
No tutorials copied.
No external libraries.

---

## 📂 Project Structure

It’s a single-file architecture:

```
poke town.py
```

Plus a local file system structure like:

```
data_file/
   └── player_name/
         ├── pok_list.txt
         ├── bag.txt
         └── player_extra.txt
```

At the time, I manually built a file-based mini database.

---

## 🧬 What I Learned (Looking Back)

Now, as a more experienced developer, I see:

* Too many global variables
* No separation of concerns
* Hardcoded data
* No class structure
* Platform-specific file paths
* Some logical bugs

But that’s not the point.

The real value was:

* System thinking
* State management intuition
* Battle logic design
* Game loop reasoning
* Persistence handling

This project trained my engineering instincts.

---

## 🏆 Why This Project Matters

This code represents:

* My first real system-level build
* My first complex state-driven program
* The moment I realized I love building engines

It wasn’t clean.

It wasn’t optimized.

But it was ambitious.

And ambition is what creates growth.

---

## 🔥 Future Plan

One day, I may:

* Refactor this using OOP
* Convert it into a Go CLI version
* Rebuild it with proper architecture
* Turn it into a multiplayer web version
* Add SQLite persistence
* Implement a state machine battle engine

And when I do, I’ll keep this version as proof of where it started.

---

## 🎯 Final Note

This repository is not just code.

It’s a timestamp of who I was as a developer in 2022.

Confident.
Curious.
Slightly overestimating myself.
But building relentlessly.

And that’s what really matters.

