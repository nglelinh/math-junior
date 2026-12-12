---
layout: thtt_article
title: "Bổ đề Bertrand về các số nguyên tố"
slug: "09-bo-de-bertrand-ve-cac-so-nguyen-to"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Lê Phúc Lữ (SV ĐH FPT TP. Hồ Chí Minh) sưu tầm và giới thiệu"
issue: 432
month: "06"
year: 2013
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/432/09-bo-de-bertrand-ve-cac-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Năm 1845 *(bài viết gốc ghi 1832)*, Bertrand nêu giả thuyết: *Với mọi số nguyên dương $n$, giữa $n$ và $2n$ luôn có ít nhất một số nguyên tố $p$* ($n < p < 2n$ với $n > 1$, còn $n = 1$ lấy $p = 2$). Chebyshev chứng minh định lí này năm 1850 bằng giải tích; đến năm 1932, Paul Erdős đưa ra phép chứng minh hoàn toàn sơ cấp dựa trên định giá hệ số nhị thức trung tâm $C_{2n}^n$.

### 1. Các bổ đề phụ

Kí hiệu $v_p(n)$ là số mũ lớn nhất của số nguyên tố $p$ trong phân tích tiêu chuẩn của $n$.

**Bổ đề 1.** *Nếu không có số nguyên tố nào thỏa $n < p \le 2n$ thì mọi ước nguyên tố của $C_{2n}^n$ đều thuộc đoạn $\left[2; \dfrac{2n}{3}\right]$.*

*Chứng minh.* Với mọi số nguyên tố $p$ thỏa $\dfrac{2n}{3} < p \le n$, ta có $2p \le 2n < 3p$ và $p \le n < 2p$, nên

$$v_p(C_{2n}^n) = v_p\bigl((2n)!\bigr) - 2v_p(n!) = 2 - 2 \cdot 1 = 0.$$

Do đó $C_{2n}^n$ không có ước nguyên tố nào trong $\left(\dfrac{2n}{3}; n\right]$. $\blacksquare$

**Bổ đề 2.** *Nếu $p$ là ước nguyên tố của $C_{2n}^n$ thì $p^{v_p(C_{2n}^n)} \le 2n$.*

*Chứng minh.* Chọn $r(p) \in \mathbb{N}^*$ duy nhất sao cho $p^{r(p)} \le 2n < p^{r(p)+1}$. Dùng $0 \le [2x] - 2[x] \le 1$:

$$v_p(C_{2n}^n) = \sum_{i=1}^{r(p)}\left(\left[\frac{2n}{p^i}\right] - 2\left[\frac{n}{p^i}\right]\right) \le \sum_{i=1}^{r(p)} 1 = r(p) \implies p^{v_p(C_{2n}^n)} \le p^{r(p)} \le 2n. \quad \blacksquare$$

**Bổ đề 3.** *Với mọi $n \in \mathbb{N}^*$, tích tất cả các số nguyên tố không vượt quá $n$ thỏa mãn $\prod_{p \le n} p \le 4^n$.*

*Chứng minh.* Quy nạp theo $n$. Đúng với $n = 2, 3$. Nếu $n > 2$ chẵn thì $\prod_{p \le n} p = \prod_{p \le n-1} p \le 4^{n-1} < 4^n$. Nếu $n = 2m + 1$ ($m \ge 2$) thì mọi số nguyên tố $m + 1 < p \le 2m + 1$ đều là ước của $C_{2m+1}^m$, mà $2C_{2m+1}^m \le 2^{2m+1} \implies C_{2m+1}^m \le 4^m$. Suy ra

$$\prod_{p \le 2m+1} p = \left(\prod_{p \le m+1} p\right)\left(\prod_{m+1 < p \le 2m+1} p\right) \le 4^{m+1} \cdot C_{2m+1}^m \le 4^{m+1} \cdot 4^m = 4^{2m+1}. \quad \blacksquare$$

**Bổ đề 4.** *Với mọi $n \in \mathbb{N}^*$, ta có $C_{2n}^n \ge \dfrac{4^n}{2n+1}$.*

*Chứng minh.* Quy nạp theo $n$: với $n = 1$ đúng; bước quy nạp:

$$C_{2k+2}^{k+1} = C_{2k}^k \cdot \frac{(2k+1)(2k+2)}{(k+1)^2} \ge \frac{4^k}{2k+1} \cdot \frac{(2k+1)(2k+2)}{(k+1)^2} > \frac{4^{k+1}}{2k+3}. \quad \blacksquare$$

### 2. Chứng minh Bổ đề Bertrand

**Cách 1 (Phản chứng theo Erdős).**
- Xét dãy số nguyên tố $2, 3, 5, 7, 13, 23, 43, 83, 163, 317, 631, 1259$ (mỗi số nhỏ hơn gấp đôi số liền trước), suy ra Bổ đề đúng với mọi $n < 1024$.
- Giả sử tồn tại $n \ge 1024$ sao cho không có số nguyên tố nào giữa $n$ và $2n$. Theo các Bổ đề 1–4:

$$\frac{4^n}{2n+1} \le C_{2n}^n = \prod_{2 \le p \le \frac{2n}{3}} p^{v_p} \le \left(\prod_{2 \le p \le \sqrt{2n}} p^{v_p}\right)\left(\prod_{\sqrt{2n} < p \le \frac{2n}{3}} p\right) \le (2n)^{\sqrt{2n}} \cdot 4^{\frac{2n}{3}}.$$

Suy ra $4^{\frac{n}{3}} \le (2n+1)(2n)^{\sqrt{2n}}$, lấy $\log_2$ hai vế:

$$\frac{2n}{3} \le \log_2(2n+1) + \sqrt{2n}\log_2(2n). \tag{**}$$

Tại $n = 1024$, vế trái là $\dfrac{2048}{3} > 682$, còn vế phải nhỏ hơn $12 + 32 \cdot \dfrac{3}{2} \cdot 11 = 540 < 682$ (mâu thuẫn), và vế trái tăng nhanh hơn vế phải với mọi $n \ge 1024$. Vậy Bổ đề Bertrand được chứng minh. $\blacksquare$

**Cách 2 (Quy nạp trực tiếp).** Kiểm tra trực tiếp với $1 < n \le 164$. Với $n \ge 164$, nếu $p$ là số nguyên tố trong $(n-1; 2n-2)$ và $p > n$ thì xong; nếu $p = n$, kí hiệu $P_n$ là tích các lũy thừa nguyên tố (gồm ước $p \le n$) chia hết $C_{2n}^n$. Phân nhóm các ước nguyên tố trong $\left[2; \frac{2n}{3}\right]$ theo $k = [\log_q(2n)]$, ta chặn được

$$P_n \le 4^{\frac{2n}{3} + \sqrt{2n} + \sqrt[3]{2n} + (2n)^{\frac{67}{124}}} < 4^{\frac{26}{27}n},$$

trong khi $C_{2n}^n > 4^{\frac{26}{27}n}$ với mọi $n \ge 50$ (kiểm tra tại $n = 50$ và quy nạp bằng $\dfrac{C_{2n+2}^{n+1}}{C_{2n}^n} > 4^{\frac{26}{27}}$). Do đó $P_n < C_{2n}^n$, chứng tỏ $C_{2n}^n$ có ước nguyên tố $q > n$, tất yếu $q \in \{n+1, \dots, 2n\}$. $\blacksquare$

### Bài tập

1. Chứng minh với mọi $n > 1$, $n!$ không là số chính phương.
2. Chứng minh nếu $n \ge 2k$ ($n, k \in \mathbb{N}^*$) thì $C_n^k$ luôn có ước nguyên tố lớn hơn $k$.
3. Chứng minh mọi số nguyên dương đều biểu diễn được thành tổng các số nguyên tố phân biệt (hoặc cộng thêm $1$).
4. Chứng minh nếu $p_n$ là số nguyên tố thứ $n$ thì $p_{n+1}^2 < p_1p_2\cdots p_n$ *(với $n \ge 4$)*.
5. Có tồn tại dãy hữu hạn $a_{2011} > \dots > a_2 > a_1 = 2011$ thỏa mãn đồng thời: (1) Mọi số nguyên trong $(2011; a_{2011})$ không thuộc dãy đều là hợp số; (2) $A = \dfrac{2012}{a_1} + \dfrac{2012}{a_2} + \dots + \dfrac{2012}{a_{2011}}$ là số nguyên?
6. Giả sử giả thuyết Goldbach đúng (mọi số chẵn $> 2$ là tổng hai số nguyên tố), hãy chứng minh Bổ đề Bertrand.
