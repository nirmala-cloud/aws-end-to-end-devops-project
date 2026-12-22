output "app_server_public_ip" {
  description = "Public IP of the application EC2"
  value       = aws_instance.app_server.public_ip
}

output "app_server_public_dns" {
  description = "Public DNS of the application EC2"
  value       = aws_instance.app_server.public_dns
}
