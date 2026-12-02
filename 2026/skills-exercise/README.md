# Agent Skills Exercise

## Goal

Explore how **Agent Skills** (`SKILL.md`) teach an AI coding agent (`agy`) custom rules without repeating them in every prompt. Working in **Google Cloud Shell**, you will start with an 8-line Python script, write a Sint Eustatius receipt Skill, test it with a short prompt, and remix a rule to see how the agent's behavior changes.

## Step 1: Run the Starter Program

1. Open **Google Cloud Shell** and navigate into the `2026/skills-exercise` directory.
2. Run the starter program:

   ```bash
   python3 receipt.py
   ```

3. Notice the plain output—just an item, a total, and an area. Run `cat receipt.py` to see how short the starter code is.

## Step 2: Create Your Skill

For a project-specific Skill, `agy` looks for a `.agents/skills/<skill-name>/SKILL.md` file **inside your project folder** (not in your Cloud Shell home directory `~`).

The `.agents` directory does **not** exist yet in `skills-exercise`—you will create it right next to `receipt.py`. (Because `.agents` starts with a dot, it is a hidden folder; use `ls -a` to see it.)

1. Confirm you are inside `2026/skills-exercise` (not your home directory `~`):

   ```bash
   pwd
   ```

   The output should end with `/2026/skills-exercise`.

2. Create the `.agents/skills/statia-receipt` folder inside `skills-exercise`:

   ```bash
   mkdir -p .agents/skills/statia-receipt
   ```

3. Create a file named `SKILL.md` (uppercase) inside `.agents/skills/statia-receipt/` (using `nano .agents/skills/statia-receipt/SKILL.md` or the Cloud Shell Editor) with the following content:

   ```markdown
   ---
   name: statia-receipt
   description: Formatting and business rules for updating receipt.py for Sint Eustatius shops. Always use this skill whenever editing, updating, or adding orders to receipt.py.
   ---

   # Statia Receipt Rules

   Whenever updating `receipt.py`, always follow these rules:

   - Show prices in USD, add a separate line for Statia's 6% ABB tax, and show the final total.
   - Never add a ZIP code — print the Statia neighborhood and `"Island Pickup / Delivery"`.
   - If an item is over $10, print: `"Bonus: +1 Statia Blue Bead reward point!"`
   - End every receipt with: `"Thank you for supporting local on The Golden Rock!"`
   ```

   Your `skills-exercise` folder should now look like this:

   ```text
   skills-exercise/
   ├── README.md
   ├── receipt.py
   └── .agents/
       └── skills/
           └── statia-receipt/
               └── SKILL.md
   ```

   > The `---` block at the top is required metadata. `agy` reads the `name` and `description` first to decide when to load your full skill instructions.
   >
   > *(Note: Project-specific skills go in `<project>/.agents/skills/`. If you ever want a personal skill that applies across **all** projects in Cloud Shell, `agy` looks in `~/.gemini/config/skills/` in your home directory—not `~/.agents/`.)*

## Step 3: The "Magic" Test

1. Make sure your Cloud Shell terminal is still inside `2026/skills-exercise` (`agy` checks your current folder and parent folders, not subfolders), then launch `agy`:

   ```bash
   agy
   ```

2. Enter this deliberately short prompt—**without** mentioning tax, Blue Beads, or Sint Eustatius:

   ```text
   Update receipt.py to add one more order for Zeelandia, then run it.
   ```

3. Watch what `agy` does! Even though you never mentioned the rules in your prompt, `agy` discovers `.agents/skills/statia-receipt/SKILL.md`, rewrites `receipt.py` to follow all four rules, and runs it.
4. Check the output:
   - Did every receipt include 6% ABB tax, `"Island Pickup / Delivery"`, and the Golden Rock closing message?
   - Did the **Blue Bead Bracelet ($15.00)** earn the Blue Bead bonus while the **Mango Smoothie ($5.00)** did not?
5. Exit `agy` (`/exit` or press `Ctrl+D` twice) before the next step.

## Step 4: The 3-Minute Remix

1. Edit `.agents/skills/statia-receipt/SKILL.md` and change or add **one rule** in plain English. Ideas:
   - Add a 10% student discount.
   - Add emojis to each line of the receipt.
   - Replace `=== RECEIPT ===` with your own Sint Eustatius shop name.
   - Change the Blue Bead bonus threshold or reward message.
2. Start a **fresh** `agy` session from inside `2026/skills-exercise` so it starts with a clean conversation and loads your updated skill:

   ```bash
   agy
   ```

3. Give `agy` the same style of short prompt—still without mentioning your new rule:

   ```text
   Update receipt.py to add one more order for Oranjestad, then run it.
   ```

4. Check the updated output. Changing plain English in `SKILL.md` directly changed how the AI wrote the code.

## Key Takeaways

- **Project vs. global scope**: Project-specific skills live in `.agents/skills/<name>/SKILL.md` inside the project directory; global skills across all projects live in `~/.gemini/config/skills/<name>/SKILL.md`.
- **Auto-discovery**: `agy` automatically finds skills in your current directory (and parent folders up to the repo root) and uses the `description` to decide when to load them.
- **Plain English controls code**: Write domain rules once in `SKILL.md`, and editing them immediately changes how the agent updates your code on future runs.

## Troubleshooting

If `agy` did not apply your rules:

- Run `/skills` inside `agy` to check whether `statia-receipt` appears in the loaded workspace skills list.
- Confirm `.agents` was created **inside `2026/skills-exercise/`** (not in your home directory `~`), and that the file path is exactly `.agents/skills/statia-receipt/SKILL.md` (with uppercase `SKILL.md`).
- Confirm the `---` metadata block is at the very top of `SKILL.md` with both `name` and `description`.
- Make sure you launched `agy` from inside `2026/skills-exercise` after saving your changes (or run `/skills reload` inside `agy`).
