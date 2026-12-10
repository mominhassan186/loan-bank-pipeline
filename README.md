# Loan Bank Data Pipeline

A two-phase data engineering project that generates synthetic bank loan data and transforms it into structured tables using Databricks.

## Phase 1: Data Generation

**Tools:** Python, Faker, MongoDB, Docker, uv

- Generated synthetic customer and loan application data using Faker.
- Stored the generated records in MongoDB.
- Exported the data as a JSON file for the next phase.

## Phase 2: Data Transformation

**Tools:** Python, PySpark, YAML, Databricks

- Loaded the JSON data into Databricks.
- Used a YAML mapping file to define table structures and column mappings.
- Transformed nested JSON data into two structured tables:
  - **Customers** – customer details.
  - **Loan Applications** – loan and application details.
- Removed duplicate customer records and saved both tables in Databricks.

## In Simple Words:
I am using YAML file as a cheat sheet for my python to read the file of json. YAML defines how to read the JSON data.
Pyspark (Python code) is reading the YAML file that has all the instructions and then using that YAML instructions to read the JSON File and turning it into Stuctured Data.

## Project Outcome

- 5,000 loan applications processed.
- 2,446 unique customer records created.
- Two structured tables available in Databricks.

## Project Structure

```text
Loan Bank Data Pipeline/
│
├── 1-data-generation/
│   ├── generate_data.py
│   ├── loan_applications.json
│   ├── pyproject.toml
│   └── uv.lock
│
├── 2-json-to-databricks/
│   ├── data/
│   │   └── loan_applications.json
│   ├── loan_json_transformation.ipynb
│   ├── mapping.yaml
│   ├── pyproject.toml
│   └── uv.lock
│
├── .gitignore
└── README.md
```

## Data Flow

```mermaid
flowchart TD
    subgraph P1["Phase 1: Data Generation"]
        A["Python + Faker"] --> B["Synthetic Loan Data"]
        B --> C["MongoDB"]
        C --> D["JSON Export"]
    end

    D --> E["JSON File"]

    subgraph P2["Phase 2: Data Transformation"]
        E --> F["PySpark"]
        G["mapping.yaml"] --> F
        F --> H["Customers Table"]
        F --> I["Loan Applications Table"]
        H --> J["Databricks"]
        I --> J
    end
```

*All data used in this project is synthetic and generated for demonstration purposes.*
