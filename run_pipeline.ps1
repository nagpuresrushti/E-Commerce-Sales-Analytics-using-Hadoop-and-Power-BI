Write-Host "Starting E-Commerce Hadoop Pipeline..." -ForegroundColor Green

# Ensure cluster is up
Write-Host "Checking if Docker containers are running..."
docker-compose up -d

Write-Host "Waiting for cluster to be ready (30s)..."
Start-Sleep -Seconds 30

# Upload data to HDFS
Write-Host "Uploading data to HDFS..."
docker exec -it namenode hdfs dfs -mkdir -p /input
docker exec -it namenode hdfs dfs -put -f /data/ecommerce.csv /input/

# Remove old output directory
docker exec -it namenode hdfs dfs -rm -r -f /output

# Copy python scripts to appropriate path
docker exec -it namenode mkdir -p /tmp/scripts
docker exec -it namenode cp /opt/hadoop-3.2.1/share/hadoop/mapreduce/mapper.py /tmp/scripts/mapper.py
docker exec -it namenode cp /opt/hadoop-3.2.1/share/hadoop/mapreduce/reducer.py /tmp/scripts/reducer.py
docker exec -it namenode chmod +x /tmp/scripts/mapper.py /tmp/scripts/reducer.py

# Run MapReduce job
Write-Host "Running Hadoop Streaming MapReduce job..."
docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar `
  -files /tmp/scripts/mapper.py,/tmp/scripts/reducer.py `
  -mapper "python3 mapper.py" `
  -reducer "python3 reducer.py" `
  -input /input/ecommerce.csv `
  -output /output

# Extract results out
Write-Host "Retrieving results..."
docker exec -it namenode hdfs dfs -cat /output/part-00000 > sales_output.csv

Write-Host "Pipeline finished! Output saved to sales_output.csv" -ForegroundColor Green
Write-Host "You can now load sales_output.csv into Power BI." -ForegroundColor Green
