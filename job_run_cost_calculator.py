# Databricks notebook source
# DBTITLE 1,Job Run Cost Calculator
# MAGIC %md
# MAGIC # Job Run Cost Calculator
# MAGIC
# MAGIC Calculate the cost of Databricks job runs (using run_id) in DBUs and USD using system.billing tables.
# MAGIC
# MAGIC **Data Delay**: Usage data typically appears 1-2 hours after run completion (sometimes up to 24 hours)
# MAGIC
# MAGIC **Pricing**: Costs use effective list prices which account for promotional pricing

# COMMAND ----------

# DBTITLE 1,Configuration
# MAGIC %md
# MAGIC ## Configuration

# COMMAND ----------

dbutils.widgets.text("run_id", "1005223912663464", "Job Run ID") #change here run_id
run_id = dbutils.widgets.get("run_id")
print(f"Analyzing costs for run ID: {run_id}")

# COMMAND ----------

# DBTITLE 1,Cost Query
# MAGIC %md
# MAGIC ## Cost Query

# COMMAND ----------

# DBTITLE 1,Calculate Job Run Cost
def job_run_costs(run_id):
    result = spark.sql(f"""
        SELECT 
        u.usage_metadata.job_id,
        u.usage_metadata.job_run_id,
        u.usage_date,
        u.sku_name,
        u.cloud,  
        ROUND(SUM(u.usage_quantity), 2) as total_dbus,
        ROUND(SUM(u.usage_quantity * lp.pricing.effective_list.default), 2) as total_cost_usd
        FROM system.billing.usage u
        LEFT JOIN system.billing.list_prices lp
        ON u.sku_name = lp.sku_name 
        AND u.cloud = lp.cloud
        AND u.usage_start_time >= lp.price_start_time
        AND (lp.price_end_time IS NULL OR u.usage_start_time < lp.price_end_time)
        WHERE u.usage_metadata.job_run_id = {run_id}
        --AND u.usage_date >= current_date() - INTERVAL 30 DAYS -- if need filter a interval
        GROUP BY all;
        """
    )
    return display(result)

# COMMAND ----------

# DBTITLE 1,result
job_run_costs(run_id)