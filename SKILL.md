# Job Cost Calculator

## When to Use This Skill

Load this skill when the user asks about:
- Cost of a Databricks job (using `job_id`)
- Cost of a specific job run (using `run_id`)
- DBU usage for jobs or job runs
- USD cost breakdown for jobs or job runs
- Historical cost analysis of job executions

## Overview

This skill provides two Python functions that query Databricks `system.billing` tables to calculate costs:
1. **`job_costs(job_id)`** - Calculates total cost for all runs of a specific job
2. **`job_run_costs(run_id)`** - Calculates cost for a single job run

## Important Notes

**Data Delay**: Usage data typically appears 1-2 hours after run completion, sometimes up to 24 hours. If the user reports "no data" or zero cost for a recent run, explain this delay and suggest checking again later.

**Pricing**: Costs use effective list prices from `system.billing.list_prices`, which account for promotional pricing and regional variations.

**System Tables Required**: Both functions require access to:
- `system.billing.usage` - Contains usage records with DBU consumption
- `system.billing.list_prices` - Contains pricing information per SKU and cloud

## Implementation

The implementation code is available in the reference notebooks:

**Function 1: Calculate Cost by Job ID**
- Source: `/Users/mayferreira012@gmail.com/.assistant/skills/job_cost_calculator`
- Use when user provides a `job_id`
- Returns: job_id, sku_name, cloud, total_dbus, total_cost_usd
- Groups all runs of a job and sums DBU consumption and costs

**Function 2: Calculate Cost by Run ID**
- Source: `/Users/mayferreira012@gmail.com/.assistant/skills/job_run_cost_calculator`
- Use when user provides a `run_id`
- Returns: job_id, job_run_id, usage_date, sku_name, cloud, total_dbus, total_cost_usd
- Shows cost for a single job execution

## Query Logic

Both functions:
1. JOIN `system.billing.usage` with `system.billing.list_prices` on sku_name, cloud, and time range
2. Filter by job_id or run_id in the usage_metadata
3. Calculate total_dbus as SUM of usage_quantity
4. Calculate total_cost_usd as SUM of (usage_quantity × effective_list_price)
5. Group by all non-aggregated columns

Optional time filtering can be added: `AND u.usage_date >= current_date() - INTERVAL 30 DAYS`

## Workflow

When the user asks about job costs:

1. **Identify identifier type** - job_id or run_id?
2. **Select appropriate function** - Use `job_costs()` or `job_run_costs()`
3. **Read the reference notebook** to get the complete implementation
4. **Create cells** with the function definition and function call
5. **Run and analyze** the results
6. **Explain findings** - Summarize DBUs, cost, SKU breakdown
7. **If no data** - Explain the 1-2 hour data delay

## Troubleshooting

**No results returned:**
- Verify the identifier is correct (job_id or run_id exists)
- Check usage data has propagated (1-2 hour delay)
- Confirm access to `system.billing` tables

**NULL costs:**
- Pricing data may be missing for the SKU/cloud/time combination
- Verify `system.billing.list_prices` contains the relevant SKU

**Partial data:**
- Usage records may still be arriving
- Long-running jobs may span multiple billing records
