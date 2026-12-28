resource "aws_secretsmanager_secret" "app" {
  name = "dme/dev/app-token"
  recovery_window_in_days = 7
  tags = { Environment = "dev" }
}
