---
layout: thtt_article
title: "Bài toán biển số xe & Trao đổi về bài báo «Bài toán hai màu»"
slug: "14-ban-co-biet-va-trao-doi-bai-toan-hai-mau"
section: "Bạn có biết? & Trao đổi"
author: "Trịnh Đức Thắng (Viện Chiến lược và Phát triển GTVT) & Nguyễn Đăng Quang (NXB Giáo dục)"
issue: 347
month: "05"
year: 2006
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/347/14-ban-co-biet-va-trao-doi-bai-toan-hai-mau/
---

## Bạn có biết?: Bài toán biển số xe
*(Trịnh Đức Thắng — Viện Chiến lược và Phát triển GTVT)*

Viện sĩ Lev D. Landau khi đi xe hơi thường đố người cùng đi trò chơi giải trí với biển số ô tô gồm 4 chữ số $a, b, c, d$: dùng các phép tính số học và hàm sơ cấp để tạo ra một đẳng thức giữa cặp số đầu $(a; b)$ và cặp số sau $(c; d)$ theo đúng thứ tự các chữ số.

Nhận thấy với mọi cặp số $(a; b)$ có tổng hoặc tích $\ge 6$, vì $n!$ với $n \ge 6$ chia hết cho $360$, ta luôn có:

$$\sin[(a \times b)!]^\circ = 0, \quad \sin[(a + b)!]^\circ = 0, \qquad \cos[(a \times b)!]^\circ = 1, \quad \cos[(a + b)!]^\circ = 1.$$

Do đó chỉ cần kiểm tra các cặp có tổng hoặc tích nhỏ hơn $6$, gồm:
- $(0; 0), (0; 1), (0; 2), (0; 3), (0; 4), (0; 5)$: có $0 \times b = 0$ và $(0 \times b)! = 1$ (vì $0! = 1$).
- $(1; 0), (1; 1), (1; 2), (1; 3), (1; 4)$: có $1^b = 1$.
- $(2; 0), (2; 1), (2; 2), (3; 0), (3; 1)$:
  - $2 \times 0 = 0$, $(2 \times 0)! = 1$;
  - $\log_2 1 = 0$, $2 - 1 = 1$;
  - $2 - 2 = 0$, $\log_2 2 = 1$;
  - $3 \times 0 = 0$, $(3 \times 0)! = 1$;
  - $\log_3 1 = 0$, $\sqrt[3]{1} = 1$.
- $(4; 0), (4; 1), (5; 0)$:
  - $4 \times 0 = 0$, $(4 \times 0)! = 1$;
  - $\log_4 1 = 0$, $\sqrt[4]{1} = 1$;
  - $5 \times 0 = 0$, $(5 \times 0)! = 1$.

Vì mọi cặp chữ số đều biểu diễn được về $0$ hoặc $1$, bài toán luôn có lời giải!

**Một vài ví dụ cụ thể:**
- $7731$: $7 - 7 = \log_3 1$;
- $6012$: $6^0 = 1^2$;
- $0123$: $0 + 1 = -(2 - 3)$;
- $9031$: $\cos[(9 + 0)!]^\circ = \sqrt[3]{1}$;
- $4851$: $\sin[(4 \times 8)!]^\circ = \sin[(5 + 1)!]^\circ$.

---

## Trao đổi về bài báo «Bài toán hai màu»
*(Toán học và Tuổi trẻ số 346, tháng 4/2006 — Nguyễn Đăng Quang, NXB Giáo dục)*

Trong bài báo ở số 346 (tác giả Nguyễn Văn Thiêm phỏng theo *La Recherche* tháng 4-2005), có nhận định: *"Ta hãy thử cùng xem xét bài toán này với một bản đồ phẳng, trên đó mỗi nước đều có hình dạng là một phần của hình tròn, các biên giới đều là các cung tròn. Kết quả vẫn đúng"*.

Diễn đạt như vậy chưa chính xác. Xét phản ví dụ ở **hình 1**: mỗi miền đều có biên giới là các cung tròn, nhưng miền đánh dấu `?` không thể tô trắng (sẽ trùng hình tròn lớn $A$) và cũng không thể tô đen (sẽ trùng miền đen kề nó).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/hai-mau-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bản đồ tạo bởi cung tròn không tô được bằng 2 màu">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/hai-mau-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bản đồ tạo bởi 3 đường tròn khép kín tô được bằng 2 màu">
  <figcaption>Hình 2</figcaption>
</figure>

Bài toán chỉ đúng khi bản đồ được lập bởi các **đường tròn khép kín** (chứ không phải các cung tròn rời). Ở ví dụ trên, nếu thay cung tròn $C$ bằng cả đường tròn $C$ thì bản đồ tô được hai màu ngay (**hình 2**).

Tương tự, nếu thay giả thiết *"một số đường thẳng"* bằng *"một số tia"* hay *"một số đoạn thẳng"* thì kết quả hai màu cũng không còn đúng, như minh họa với ba miền I, II, III ở **hình 3**.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/figures/hai-mau-hinh-3.svg' | relative_url }}" alt="Hình 3 — Ba miền tạo bởi đoạn thẳng đôi một kề nhau">
  <figcaption>Hình 3</figcaption>
</figure>
