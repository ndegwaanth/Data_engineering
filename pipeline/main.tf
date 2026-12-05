resource "local_file" "hello" {
  content  = "Terraform is working!"
  filename = "${path.module}/hello.txt"
}
