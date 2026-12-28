resource "aws_ssm_parameter" "environment" {
  name  = "/dme/dev/environment"
  type  = "String"
  value = "dev"
  tags  = { Environment = "dev" }
}
