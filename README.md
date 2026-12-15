# Sales Bonus Calculator

I wrote this Python script at work in 2023 because some of my coworkers were doing their monthly bonus math by hand and wanted an easier way to see where they stood. I used the inputs we already knew: our sales-per-hour goal, hours worked, sales to date, and department tier.

When I showed the first version to my instructor, he challenged me to make it shorter. I moved the department-tier question before the calculation, applied the multiplier once, and replaced four nearly identical functions with one. I also changed the output to show the month-to-date goal, projected month-end goal, maximum-bonus sales target, current sales, and estimated bonus in one summary. The older functions are still in a comment block so you can see what I removed.

## Run it

Save the script as `sales_bonus_calculator.py`. No third-party packages are required. From the folder containing the script, run:

```sh
python sales_bonus_calculator.py
```

Enter your sales-per-hour target, hours worked, sales to date, and a department tier from one through four. For a demo, enter `100`, `10`, `1300`, and `2`. That gives a month-to-date sales target of $1,000 and an illustrative bonus estimate of $400 under the script’s rules.

## About this version

This is the original refactored command-line script, preserved as written. Some fractional percentages fall between the payout bands, and invalid tier input isn’t handled reliably. The payout rules are illustrative and aren’t official payroll guidance.
