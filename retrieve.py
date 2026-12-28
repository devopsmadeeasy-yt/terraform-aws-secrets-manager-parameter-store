def fetch_token(client):
    result = client.get_secret_value(
        SecretId="dme/dev/app-token"
    )
    return result["SecretString"]

def fetch_environment(client):
    result = client.get_parameter(
        Name="/dme/dev/environment"
    )
    return result["Parameter"]["Value"]
