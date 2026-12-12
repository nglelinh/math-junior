---
layout: thtt_article
title: "Giải trí toán học — Một ngụy biện về chuỗi vô hạn & Giải đáp: Vào tiệm cắt tóc"
slug: 15-giai-tri-toan-hoc-mot-nguy-bien-ve-chuoi-vo-han
section: "Giải trí toán học"
author: "Khánh Hữu, Lê Bích (Hà Nội)"
issue: 484
month: "10"
year: 2017
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/484/15-giai-tri-toan-hoc-mot-nguy-bien-ve-chuoi-vo-han/
---

## Một ngụy biện về chuỗi vô hạn
*(Khánh Hữu — Hà Nội)*

Cho dãy số vô hạn $(u_n)_{n \in \mathbb{N}^*}$, tổng vô hạn $\displaystyle\sum_{n=1}^\infty u_n$ gọi là một **chuỗi số** với tổng riêng thứ $n$ là $S_n = u_1 + u_2 + \dots + u_n$. Chuỗi gọi là **hội tụ** nếu tồn tại giới hạn hữu hạn $\lim S_n = S$; ngược lại gọi là **phân kỳ**.

Xét hai ví dụ «nghịch lý» sau:

**Ví dụ 1.** Xét $S = 1 - 1 + 1 - 1 + 1 - 1 + \dots$
- Nhóm cặp $(1 - 1) + (1 - 1) + \dots$ cho $S = 0$.
- Nhóm $1 - (1 - 1) - (1 - 1) - \dots$ cho $S = 1$.
Suy ra $1 = 0$?!

**Ví dụ 2.** Xét $S = 1 + 2 + 4 + 8 + 16 + 32 + 64 + \dots$ (rõ ràng dương).
Ta có $S - 1 = 2 + 4 + 8 + \dots = 2S \Rightarrow S = -1$, suy ra $-1$ là số dương?!

**Giải thích:** Sai lầm nằm ở việc áp dụng các phép nhóm hạng tử và phép nhân/trừ đại số như với tổng hữu hạn lên các **chuỗi phân kỳ** (không có tổng hữu hạn). So sánh với chuỗi **hội tụ**:
$$S = 1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots$$
Khi đó $2S = 2 + S \Rightarrow S = 2$ là hoàn toàn hợp lệ vì chuỗi hội tụ.

---

## Giải đáp bài: Vào tiệm cắt tóc
*(Đề đăng trên TH&TT số 482, tháng 8/2017 — Lê Bích, Hà Nội)*

Gọi số tiền ban đầu của anh thợ là $x$ (nghìn đồng, $x > 0$).
- Sau khi $A$ trả đúng số tiền có trong ngăn kéo rồi lấy lại 20 nghìn đồng tiền thừa, ngăn kéo còn $2x - 20$ (nghìn đồng).
- Sau khi $B$ đi, còn $2(2x - 20) - 20 = 4x - 60$ (nghìn đồng).
- Sau khi $C$ đi, còn $2(4x - 60) - 20 = 8x - 140$ (nghìn đồng).

Do ngăn kéo hết sạch tiền nên $8x - 140 = 0 \Rightarrow x = 17{,}5$. Vậy ban đầu anh thợ có **17.500 đồng**.
*(Hoan nghênh bạn Đoàn Phú Thành, 10 Toán 1, THPT chuyên Hưng Yên có lời giải tốt.)*
