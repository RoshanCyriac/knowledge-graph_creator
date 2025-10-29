from google.cloud import aiplatform
from vertexai.generative_models import GenerativeModel
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Vertex AI
project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
location = os.getenv("GOOGLE_CLOUD_LOCATION")
aiplatform.init(project=project_id, location=location)

# Create model and generate response
model = GenerativeModel(os.getenv("LLM_MODEL"))
response = model.generate_content("what is car")
print("\nLLM Response:\n", response.text)

