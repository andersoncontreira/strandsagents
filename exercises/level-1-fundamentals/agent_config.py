import os

import boto3
from dotenv import load_dotenv
from strands.models import BedrockModel
load_dotenv()

#  modelo, região AWS e timeout
# us.anthropic.claude-sonnet-4-20250514-v1:0
# "gpt-5-nano"
MODEL = os.getenv("MODEL", "us.anthropic.claude-sonnet-4-20250514-v1:0")
REGION = os.getenv("REGION", "us-east-1")
TIMEOUT = int(os.getenv("TIMEOUT", "30"))
AWS_PROFILE = os.getenv("AWS_PROFILE")


def create_session() -> boto3.Session:
    """Retorna uma boto3.Session com profile se definido, ou default."""
    if AWS_PROFILE:
        return boto3.Session(profile_name=AWS_PROFILE, region_name=REGION)
    return boto3.Session(region_name=REGION)



# # Cria e retorna o objeto BedrockModel configurado
def create_model() -> BedrockModel:
    return BedrockModel(
        model_id=MODEL,
        boto_session=create_session(),
    )


if __name__ == "__main__":
    # Validar que a config carrega sem erros (imprimindo no terminal)
    # print(f"MODEL:   {MODEL!r}")
    # print(f"REGION:  {REGION!r}")
    # print(f"TIMEOUT: {TIMEOUT!r}  → tipo: {type(TIMEOUT).__name__}")

    model = create_model()

    # print(model.config)
    # print(type(model))       # confirma o tipo do objeto
    # print(dir(model))        # lista todos atributos/métodos disponíveis


    # Veja o que get_config() retorna (pode diferir de .config)
    # print("get_config():", model.get_config())
    print("config:", model.config)
    print("client region:", model.client.meta.region_name)  # boto3 guarda aqui