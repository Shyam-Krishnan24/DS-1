
import kagglehub

# Download the latest version of the Olist dataset
dataset_path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce",
    output_dir="../02_Datasets"
)

print("Dataset downloaded successfully!")
print(f"Dataset location: {dataset_path}")
