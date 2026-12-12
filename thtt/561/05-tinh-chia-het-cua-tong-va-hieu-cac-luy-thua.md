---
layout: thtt_article
title: "Tính chia hết của tổng và hiệu các lũy thừa"
slug: "05-tinh-chia-het-cua-tong-va-hieu-cac-luy-thua"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Kim Sổ (Hội Toán học Hà Nội)"
issue: 561
month: 3
year: 2024
magazine_pages: "17–19"
pages: "17–19"
lang: vi
permalink: /thtt/561/05-tinh-chia-het-cua-tong-va-hieu-cac-luy-thua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Phép chia trên tập số nguyên có những tính chất đặc thù riêng biệt, là nền tảng cho lý thuyết số với nhiều công trình kinh điển của Pierre de Fermat, Leonhard Euler, Johann Carl Friedrich Gauss... Khi giải quyết các bài toán chia hết có chứa lũy thừa lớn, ta cần vận dụng linh hoạt các định lý số học cơ bản.

## Kiến thức cần thiết

**1. Khái niệm đồng dư thức.** Cho số nguyên dương $m$ và các số nguyên $a, b$. Nếu $a$ và $b$ có cùng số dư khi chia cho $m$ thì ta nói $a$ đồng dư với $b$ theo modulo $m$, kí hiệu $a \equiv b \pmod m$.

**2. Định lý Fermat nhỏ.** Với $p$ là số nguyên tố và mọi số nguyên $a$, ta có $a^p \equiv a \pmod p$. Đặc biệt, nếu $p \nmid a$ thì $a^{p-1} \equiv 1 \pmod p$.

**3. Định lý Euler.** Với $n \in \mathbb{N}^*$ và $\gcd(a, n) = 1$, ta có $a^{\varphi(n)} \equiv 1 \pmod n$, trong đó $\varphi(n)$ là phi hàm Euler. Nếu $n = p_1^{\alpha_1} p_2^{\alpha_2} \cdots p_k^{\alpha_k}$ là phân tích chính tắc thì
$$\varphi(n) = n\left(1 - \frac{1}{p_1}\right)\left(1 - \frac{1}{p_2}\right)\cdots\left(1 - \frac{1}{p_k}\right).$$

**4. Bổ đề LTE (Lifting The Exponent Lemma).** Với số nguyên tố $p$, số nguyên $a$ và $\alpha \in \mathbb{N}$, ta kí hiệu $p^\alpha \parallel a$ hay $v_p(a) = \alpha$ nếu $p^\alpha \mid a$ nhưng $p^{\alpha+1} \nmid a$.
- *Với $p$ nguyên tố lẻ:* Nếu $a, b \in \mathbb{Z}, n \in \mathbb{N}^*$ thỏa mãn $p \mid (a - b)$ và $p \nmid a, p \nmid b$ thì
$$v_p(a^n - b^n) = v_p(a - b) + v_p(n).$$
Đặc biệt khi $2 \nmid n$, $p \mid (a + b)$ và $p \nmid a, p \nmid b$ thì
$$v_p(a^n + b^n) = v_p(a + b) + v_p(n).$$
- *Với $p = 2$:* Nếu $a, b \in \mathbb{Z}, n \in \mathbb{N}^*$ thỏa mãn $2 \mid n$ và $2 \nmid a, 2 \nmid b$ thì
$$v_2(a^n - b^n) = v_2(a + b) + v_2(a - b) + v_2(n) - 1.$$

## Các bài toán áp dụng

**Bài toán 1.** *Chứng minh rằng tồn tại vô số số nguyên dương $n$ để $2024^n - 1$ chia hết cho $n$.*

*Lời giải.* Xét dãy $\{u_n\}$ xác định bởi
$$\begin{cases} u_1 = 1 \\ u_{n+1} = 2024^{u_n} - 1. \end{cases}$$
Ta chứng minh bằng quy nạp rằng $(2024^{u_n} - 1) \vdots u_n$ với mọi $n \in \mathbb{N}^*$.
- Với $n = 1$: $u_1 = 1$ và $2024^1 - 1 = 2023 \vdots 1$.
- Giả sử đúng tới $n = k$, tức $(2024^{u_k} - 1) \vdots u_k$. Khi đó $u_{k+1} = 2024^{u_k} - 1 = v \cdot u_k$ ($v \in \mathbb{N}^*$). Suy ra:
$$2024^{u_{k+1}} - 1 = 2024^{v \cdot u_k} - 1 = (2024^{u_k})^v - 1 \vdots (2024^{u_k} - 1) = u_{k+1}.$$
Vì $\{u_n\}$ là dãy tăng vô hạn nên có vô số số nguyên dương $n$ thỏa mãn.

**Bài toán 2.** *Cho $a$ là số tự nhiên lớn hơn $2$. Khi đó luôn tồn tại vô số số nguyên dương $n$ để $a^n - 1$ chia hết cho $n$.*

Chứng minh hoàn toàn tương tự Bài toán 1 với dãy tăng $\{u_n\}$ cho bởi $u_1 = 1, u_{n+1} = a^{u_n} - 1$. Lưu ý rằng khi $a = 2$ thì $u_n = 1\ (\forall n \in \mathbb{N}^*)$ không phải dãy tăng và khẳng định không còn đúng.

**Bài toán 3.** *Chứng minh rằng không tồn tại số nguyên dương $n \ge 2$ nào để $(2^n - 1)$ chia hết cho $n$.*

*Lời giải.* Trước hết ta chứng minh **Bổ đề:** *Cho $p$ là số nguyên tố lẻ, $d$ là số nguyên dương nhỏ nhất để $(2^d - 1) \vdots p$ và $m \in \mathbb{N}^*$ thỏa mãn $(2^m - 1) \vdots p$. Khi đó $m \vdots d$.*

*Chứng minh bổ đề:* Đặt $m = k \cdot d + r$ ($0 \le r < d$). Ta có:
$$(2^m - 1) - (2^r - 1) = 2^m - 2^r = 2^r(2^{kd} - 1) = 2^r\left[(2^d)^k - 1\right] \vdots (2^d - 1) \vdots p.$$
Suy ra $(2^r - 1) \vdots p$. Do $d$ nhỏ nhất và $0 \le r < d$ nên $r = 0$, tức $m \vdots d$.

*Trở lại bài toán:* Giả sử phản chứng tồn tại $n \ge 2$ mà $(2^n - 1) \vdots n$. Suy ra $n$ lẻ. Gọi $p$ là ước nguyên tố bé nhất của $n$, khi đó $(2^n - 1) \vdots p$. Theo định lý Fermat bé thì $(2^{p-1} - 1) \vdots p$. Gọi $d$ là số nguyên dương nhỏ nhất sao cho $(2^d - 1) \vdots p$; theo bổ đề suy ra $n \vdots d$ và $(p - 1) \vdots d$. Nhưng $\gcd(n, p - 1) = 1$ (do $p$ là ước nguyên tố nhỏ nhất của $n$) nên $d = 1 \Rightarrow (2^1 - 1) \vdots p \Rightarrow p = 1$ (mâu thuẫn). Vậy bài toán được chứng minh.

**Bài toán 4.** *Chứng minh rằng tồn tại vô số số nguyên dương $n$ để $2024^n + 1$ chia hết cho $n$.*

*Lời giải.* Nhận xét $2024 + 1 = 2025 = 3^4 \cdot 5^2$. Ta chứng minh mọi số có dạng $n = 3^k$ ($k \in \mathbb{N}^*$) đều thỏa mãn. Vì $n = 3^k$ là số lẻ, áp dụng bổ đề LTE cho $p = 3$:
$$v_3(2024^n + 1) = v_3(2024 + 1) + v_3(n) = v_3(2025) + k = 4 + k > k.$$
Do đó $n = 3^k \mid (2024^n + 1)$. Ngoài ra, xét $n = 5^k$ cũng thu được kết quả tương tự.

## Bài tập tự luyện

1. *(Tổng quát hóa Bài toán 1 & 2)* Cho $a, b \in \mathbb{N}^*$ thỏa mãn $a \ge 2 + b$. Chứng minh tồn tại vô số số nguyên dương $n$ để $a^n - b^n$ chia hết cho $n$.
2. *(Tổng quát hóa Bài toán 4)* Cho $a > 1$ nguyên dương không có dạng $2^m - 1$ ($m \in \mathbb{N}, m \ge 2$). Chứng minh tồn tại vô số số nguyên dương $n$ để $a^n + 1$ chia hết cho $n$.
3. *(Trích câu 3.b, đề thi chọn HSG lớp 12 tỉnh Vĩnh Long, năm học 2019–2020)* Chứng minh tồn tại vô số số nguyên dương $n$ để $2^n + 1$ chia hết cho $n$.
4. *(Trích đề thi vô địch toàn Liên Xô – lớp 8, năm 1978)* Chứng minh với mọi $n \in \mathbb{N}^*$, $(1978^n - 1)$ không chia hết cho $(1000^n - 1)$.
5. *(Trích câu 4, đề thi IMO 1999 tại Bucharest – Romania)* Tìm tất cả các cặp $(n, p)$ nguyên dương với $p$ là số nguyên tố sao cho $n^{p-1} \mid (p - 1)^n + 1$.
