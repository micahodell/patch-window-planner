# Patch Window Planner

A small learning project to plan server patch windows from an inventory list.
All data here is fake.

**This is not an automatic patching script.**

In a lot of manufacturing and industrial environments, automatic patching
isn't very helpful. Plants often have to pull out last minute, and once
patching starts, you can't stop it. The planner does some of the thinking
for you when you're setting up patching meetings, so you can schedule them
based on what it says.

## Notes

- `inventory.csv` is a made-up inventory to stand in for a real one.
- I'm writing the scripts myself as I learn, checking them with Claude, and
  plan to get a final check from other developers I talk to.
- The idea was inspired by my job, but there's no company data or sensitive
  information here.
- If the idea works for you, feel free to use it.

## Status

Right now it reads the inventory and prints each server's name and last
patch date. Next up: flagging overdue servers.

## How to run

From the project folder:

    python read_inventory.py

## Status and build timeline

Right now it reads the inventory and prints each server's name and last
patch date. Next up: flagging overdue servers.

### Dec 13, 2026: planning

![Planning notes: my first pass, then Claude's corrections](planning_notes_patchingplanner.png)

### Dec 13, 2026: reading the inventory

![First part of the script, reading inventory.csv](reading-inventory.png)

- Import Python's CSV tools
- Open `inventory.csv` and call it `inventoryFile`, so it closes on its own
  when I'm done
- Read it with `csvReader`, using the column headers as labels
- Go through each server row and print the server name and last patch date
