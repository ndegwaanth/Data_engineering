# Admin
docker run -d \
  -e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
  -e PGADMIN_DEFAULT_PASSWORD="anthony" \
  -v pgadmin_data:/var/lib/pgadmin \
  -p 8085:80 \
  --network=pg-network \
  --name pgadmin \
  dpage/pgadmin4

# Data ingestion
uv run python my_script.py \
  --pg-user=anthony \
  --pg-pass=sucess \
  --pg-host=localhost \
  --pg-port=5433 \
  --pg-db=crates \
  --pg-target-table=august-crates \
  --path="data/DATEWISE-AUG-NOV-CRATES.xlsx"

# pgdatabase creation
docker rm -f pgdatabase && \
docker run -d \
  -e POSTGRES_USER="anthony" \
  -e POSTGRES_PASSWORD="sucess" \
  -e POSTGRES_DB="crates" \
  -v august_crates_data:/var/lib/postgresql \
  -p 5433:5432 \
  --network=pg-network \
  --name pgdatabase \
  postgres:18

