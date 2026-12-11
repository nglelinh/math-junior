---
layout: thtt_article
title: "Chương trình rút gọn tính số liệt Fibonacci"
slug: "09-chuong-trinh-rut-gon-tinh-so-liet-fibonacci"
section: "Bạn có biết"
author: "Nguyễn Dũng"
issue: 202
month: "4"
year: 1994
magazine_pages: "Bìa 4"
pages: "Bìa 4"
lang: vi
permalink: /thtt/202/09-chuong-trinh-rut-gon-tinh-so-liet-fibonacci/
---

Trong báo THTT số 6 – 93, mục Tin học, tác giả đã nêu chương trình sau đây để tính các số hạng của số liệt Fibonacci trên máy tính bỏ túi thô sơ:

```text
      1
      M+
+    MRC   M-
-    MRC   M+
(Lặp lại hai dòng cuối)
```

Mỗi dòng của chương trình lần lượt cho các số hạng của số liệt Fibonacci: $1, 1, 2, 3, 5, 8, \dots$

Kết thúc mỗi dòng ta có một số hạng trên khung số. Số hạng lớn nhất thu được trên máy tính bỏ túi thô sơ là $u_{39} = 63245986$.

Bạn Ngô Kim Anh, lớp 12 $A_2$, PTTH Việt Trì đã gợi ý chương trình này có thể rút gọn và đưa ra một chương trình khác ngắn hơn:

```text
      1
      M+
+    MRC   =
(Lặp lại 2 dòng cuối)
```

Nhưng tiếc rằng chương trình này không phù hợp với một số máy thô sơ, ví dụ máy SANYO OX 110. Tuy vậy ý kiến của bạn Ngô Kim Anh đã giúp tác giả cải tiến chương trình trên thành chương trình sau đây:

```text
1    M+
+    MRC
     M+
(Lặp lại hai dòng cuối)
```

Chương trình đã được rút gọn rõ rệt, kết thúc mỗi dòng ta vẫn được một số hạng của số liệt. Một chi tiết nhỏ là: số hạng lớn nhất thu được bây giờ không phải là $u_{39}$ mà là:
$$u_{38} = 39088169.$$

Tác giả hoan nghênh và chân thành cám ơn bạn Ngô Kim Anh đã góp ý.
