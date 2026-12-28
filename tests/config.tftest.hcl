mock_provider "aws" {}

run "config_contract" {
  command = plan
  assert {
    condition = (
      aws_secretsmanager_secret.app.name == "dme/dev/app-token" &&
      aws_secretsmanager_secret.app.recovery_window_in_days == 7 &&
      aws_ssm_parameter.environment.name == "/dme/dev/environment" &&
      aws_ssm_parameter.environment.type == "String" &&
      aws_ssm_parameter.environment.value == "dev"
    )
    error_message = "Expected dev secret metadata and nonsecret parameter."
  }
}
