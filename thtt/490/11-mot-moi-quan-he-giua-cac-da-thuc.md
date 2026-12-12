---
layout: thtt_article
title: "Một mối quan hệ giữa các đa thức"
slug: 11-mot-moi-quan-he-giua-cac-da-thuc
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội) sưu tầm và biên soạn"
issue: 490
month: "04"
year: 2018
magazine_pages: "42–43"
pages: "42–43"
lang: vi
permalink: /thtt/490/11-mot-moi-quan-he-giua-cac-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-ban-co-biet.webp' | relative_url }}" alt="Bạn có biết?">
</figure>

Năm 1995 Andrew Wiles chứng minh Định lý lớn Fermat ($x^n + y^n = z^n$ vô nghiệm nguyên dương với $n \ge 3$). Năm 2003 P. Mihăilescu chứng minh giả thuyết Catalan ($x^y - z^t = 1$ có nghiệm duy nhất $(3; 2; 2; 3)$ với các số tự nhiên $> 1$). Phiên bản tương ứng cho đa thức — định lý Stothers (1981), được R. Mason tái phát hiện năm 1983 và Noah Snyder chứng minh rất ngắn gọn năm 1998 — lại liên kết trực tiếp những kết quả ấy.

Kí hiệu $\deg f$ là bậc của đa thức $f$, $k(f)$ là số nghiệm khác nhau (thực hoặc phức) của $f$, và $D(f) = \gcd(f, f')$. Nếu $f(x) = \alpha(x - a_1)^{n_1}\dots(x - a_r)^{n_r}$ ($\alpha \ne 0$, $a_i$ đôi một khác nhau) thì $\deg f = n_1 + \dots + n_r$ và $k(f) = r$.

**Bổ đề 1.** *$\deg f = \deg D(f) + k(f)$ với mọi đa thức $f \ne 0$.*

*Chứng minh.* Theo công thức Leibniz, $D(f) = \gcd(f, f') = \alpha(x - a_1)^{n_1 - 1}\dots(x - a_r)^{n_r - 1}$ (sai khác hằng số khác $0$), nên $\deg D(f) = (n_1 - 1) + \dots + (n_r - 1) = \deg f - k(f)$.

**Chứng minh của Noah Snyder (Định lý Stothers – Mason – Snyder).** Xét $f(x) + g(x) = h(x)$ với $f, g$ nguyên tố cùng nhau. Đặt $J(x) = f'(x)g(x) - f(x)g'(x)$ *(lưu ý: trong bài in dấu cộng do lỗi in, công thức đúng để viết qua $h$ là hiệu $f'g - fg' = h'g - hg'$)*. Rõ ràng $J(x)$ chia hết cho $D(f), D(g)$ và $D(h)$. Do $f, g, h$ đôi một nguyên tố cùng nhau nên $D(f), D(g), D(h)$ đôi một nguyên tố cùng nhau, suy ra $D(f)D(g)D(h) \mid J(x)$. Vì $\deg J \le \deg f + \deg g - 1$ nên:
$$\deg f + \deg g - 1 \ge \deg J \ge \bigl(\deg f - k(f)\bigr) + \bigl(\deg g - k(g)\bigr) + \bigl(\deg h - k(h)\bigr),$$
tức là $k(f) + k(g) + k(h) - 1 \ge \deg h$, hay $\max(\deg f, \deg g, \deg h) \le k(fgh) - 1$.

## Ba hệ quả tiêu biểu

**1. Định lý lớn Fermat đối với đa thức.** *Nếu $f, g, h$ là các đa thức nguyên tố cùng nhau, không phải tất cả đều là hằng số, thì $f^n + g^n = h^n$ không thể xảy ra với $n \ge 3$.*

*Chứng minh.* Theo định lý Stothers – Mason – Snyder, mỗi bậc $n\deg f, n\deg g, n\deg h$ không vượt quá $\deg f + \deg g + \deg h - 1$. Cộng ba bất đẳng thức lại được $n(\deg f + \deg g + \deg h) \le 3(\deg f + \deg g + \deg h - 1) \Rightarrow n < 3$.

**2. Định lý Davenport (1965).** *Nếu $f, g$ là các đa thức nguyên tố cùng nhau có bậc khác $0$ thì $\deg(f^3 - g^2) \ge \dfrac{1}{2}\deg f + 1$.*

*Chứng minh.* Nếu $\deg f^3 \ne \deg g^2$ thì $\deg(f^3 - g^2) \ge 3\deg f \ge \dfrac{1}{2}\deg f + 1$. Nếu $\deg f^3 = \deg g^2 = 6m$, đặt $F = f^3, G = g^2, H = f^3 - g^2$; áp dụng định lý trên: $6m \le \deg f + \deg g + \deg H - 1 = 5m + \deg H - 1 \Rightarrow \deg H \ge m + 1 = \dfrac{1}{2}\deg f + 1$. *(Dấu bằng xảy ra với $f(t) = t^6 + 4t^4 + 10t^2 + 6$, $g(t) = t^9 + 6t^7 + 21t^5 + 35t^3 + \dfrac{63}{2}t$.)*

**3. Phương trình $f^\alpha + g^\beta = h^\gamma$.** *Với các số tự nhiên $2 \le \alpha \le \beta \le \gamma$, phương trình $f^\alpha + g^\beta = h^\gamma$ chỉ có nghiệm đa thức nguyên tố cùng nhau (không tầm thường) khi $(\alpha, \beta, \gamma) \in \{(2, 2, \gamma), (2, 3, 3), (2, 3, 4), (2, 3, 5)\}$.*

*Chứng minh.* Đặt $a = \deg f, b = \deg g, c = \deg h$. Ta có $\alpha a, \beta b, \gamma c \le a + b + c - 1$. Cộng lại suy ra $\alpha(a + b + c) \le 3(a + b + c) - 3 \Rightarrow \alpha < 3 \Rightarrow \alpha = 2$. Khi đó $a \le b + c - 1$, suy ra $\beta(b + c) \le 4(b + c) - 4 \Rightarrow \beta \in \{2, 3\}$. Nếu $\beta = 3$ thì $2b \le a + c - 1$, kết hợp với $a \le b + c - 1$ cho $b \le 2c - 2$ và $a \le 3c - 3$, từ đó $\gamma c \le 6c - 6 \Rightarrow \gamma \le 5$.
