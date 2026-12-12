---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 Trường THPT chuyên KHTN, ĐHQG Hà Nội năm học 2019 – 2020"
slug: 02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-khtn-dhqg-ha-noi-2019-2020
section: "Hướng dẫn giải đề thi"
author: "Nguyễn Vũ Lương – Phạm Văn Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội) giới thiệu"
issue: 506
month: "08"
year: 2019
magazine_pages: "5–9"
pages: [7, 8, 9, 10, 11]
lang: vi
permalink: /thtt/506/02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-thpt-chuyen-khtn-dhqg-ha-noi-2019-2020/
---

## Vòng 1

**Câu 1.**
1) ĐK: $x \ge -\dfrac{5}{26}$. Chia hai vế cho $\sqrt{x^2 + 30}$ rồi cộng $1$ vào hai vế ta được:

$$\left(\sqrt{\frac{26x + 5}{x^2 + 30}} + 1\right)^2 = 4 \Leftrightarrow \sqrt{\frac{26x + 5}{x^2 + 30}} = 1 \Leftrightarrow x^2 - 26x + 25 = 0 \Leftrightarrow x \in \{1; 25\}.$$

2) Thế $x^2 + y^2 = 2$ vào PT thứ hai: $(x + 2y)(x^2 + 4xy + 4y^2) = 27 \Leftrightarrow (x + 2y)^3 = 27 \Leftrightarrow x + 2y = 3 \Rightarrow x = 3 - 2y$. Thay vào $x^2 + y^2 = 2$ được $5y^2 - 12y + 7 = 0 \Leftrightarrow y = 1$ hoặc $y = \dfrac{7}{5}$. Nghiệm $(x; y) \in \left\{(1; 1), \left(\dfrac{1}{5}; \dfrac{7}{5}\right)\right\}$.

**Câu 2.**
1) Vì $x, y$ nguyên nên $(x^2 - x + 1) \mid (3x - 1)$, suy ra $(x^2 - x + 1) \mid (9x^2 - 1)$. Mà $9x^2 - 1 = 9(x^2 - x + 1) + 3(3x - 1) - 7$ nên $(x^2 - x + 1) \mid 7 \Rightarrow x^2 - x + 1 \in \{1; 7\}$.
- $x^2 - x + 1 = 1 \Rightarrow x \in \{0; 1\}$. Với $x = 0 \Rightarrow y^2 = -1$ (loại); với $x = 1 \Rightarrow y \in \{1; -2\}$.
- $x^2 - x + 1 = 7 \Rightarrow x \in \{-2; 3\}$. Với $x = 3$ loại; với $x = -2 \Rightarrow y = 1$.

Vậy $(x; y) \in \{(1; 1), (1; -2), (-2; 1)\}$.

2) Vì $y \ge 1$ nên $x + \dfrac{2}{y} \ge 2$. Ta có

$$x^2 + 4 = \left(x^2 + \frac{4}{y^2}\right) + \frac{4}{y^2}(y^2 - 1) \ge \frac{1}{2}\left(x + \frac{2}{y}\right)^2 + 1 \cdot (y^2 - 1) \ge 2 + y^2 - 1 = 1 + y^2,$$

suy ra $M = \dfrac{x^2 + 4}{y^2 + 1} \ge 1$. Dấu bằng xảy ra khi $x = 1, y = 2$.

**Câu 3.**

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-01-khtn-v1-cau3.svg' | relative_url }}" alt="Hình vẽ Câu 3 Vòng 1 chuyên KHTN">
<figcaption>Hình vẽ Câu 3 (Vòng 1).</figcaption>
</figure>

1) $\triangle ABF = \triangle BCE$ (c.g.c) $\Rightarrow BF \perp CE$ tại $G$. Do đó $A, F, O, G, E$ cùng nằm trên đường tròn đường kính $EF$.
2) Theo tính chất góc tạo bởi tiếp tuyến và dây cung và 1), $\widehat{EMF} = \widehat{FEA} = \widehat{FGA} \Rightarrow EM \parallel GA$. Vì $E$ là trung điểm $AB$ nên $M$ là trung điểm $BG$.
3) Gọi $H$ là trực tâm $\triangle GAF$, $AH \cap GF = K$, $(O)$ tiếp xúc $CD$ tại $P$. Tương tự 1), $AP \perp BF$ nên $AP$ đi qua $K$, suy ra $AK \parallel EG \Rightarrow G$ là trung điểm $BK$. Lại có $GH \parallel AB$ (cùng vuông góc $AF$), suy ra $H$ là trung điểm $AK$. Chứng minh tương tự 2) ta thu được $H \in (O)$.

**Câu 4.** Do $xy + yz + zx = 1$ nên $x^2 + 1 = (x + y)(x + z)$, tương tự cho $y, z$. Đặt $A = \sum \dfrac{1}{1 + x^2} = \dfrac{2(x + y + z)}{(x + y)(y + z)(z + x)}$ và $B = \sum \dfrac{x}{\sqrt{1 + x^2}}$.
- Theo Cauchy: $B = \sum \dfrac{x}{\sqrt{(x + y)(x + z)}} \le \dfrac{1}{2}\sum \left(\dfrac{x}{x + y} + \dfrac{x}{x + z}\right) = \dfrac{3}{2}$ (1).
- Theo Bunyakovsky: $B^2 = \dfrac{\left(\sum \sqrt{x}\sqrt{xy + xz}\right)^2}{(x + y)(y + z)(z + x)} \le \dfrac{2(x + y + z)(xy + yz + zx)}{(x + y)(y + z)(z + x)} = A$ (2).

Từ (1) và (2) suy ra $B^3 = B \cdot B^2 \le \dfrac{3}{2}A \Rightarrow A \ge \dfrac{2}{3}B^3$. Dấu bằng khi $x = y = z = \dfrac{1}{\sqrt{3}}$.

## Vòng 2

**Câu 1.**
1) Hệ tương đương $\begin{cases} (x + y)(3x + y) = 8 \\ (x + y)(x^2 + xy + 2) = 8. \end{cases}$ Suy ra $x + y \ne 0$ và $x^2 + xy + 2 = 3x + y \Leftrightarrow (x - 1)(x + y - 2) = 0$.
- $x = 1 \Rightarrow y \in \{1; -5\}$.
- $x + y = 2 \Rightarrow x = 1, y = 1$.

Vậy nghiệm $(x; y) \in \{(1; 1), (1; -5)\}$.

2) ĐK: $x^2 + x \le 5$ và $-\dfrac{27}{2} \le x \le \dfrac{5}{2}$. Xét hàm đồng biến $f(t) = \dfrac{\sqrt{27 + t}}{2 + \sqrt{5 - t}}$, phương trình tương đương $x^2 + x = 2x \Leftrightarrow x \in \{0; 1\}$.

**Câu 2.**
1) Bổ đề: $a^7 - a = a(a^6 - 1)$ luôn chia hết cho $42$ với mọi $a \in \mathbb{Z}$ (vì chia hết cho $6$ và theo Fermat nhỏ chia hết cho $7$). Do đó $M \equiv (27n + 5) + 10 + (10n + 27) + 5 + (5n + 10) + 27 = 42n + 84 \equiv 0 \pmod{42}$.
2) Đặt $a = x + 4y, b = 4x + y > 0$, giả thiết trở thành $a + b + ab \ge 1$ và $P = a^2 + b^2$. Chọn $k = \sqrt{2} - 1$ (nghiệm dương của $k^2 + 2k = 1$). Cộng ba BĐT $a^2 + k^2 \ge 2ak$, $b^2 + k^2 \ge 2bk$, $k(a^2 + b^2) \ge 2abk$ ta được $(k + 1)(a^2 + b^2) + 2k^2 \ge 2k(a + b + ab) \ge 2k \Rightarrow P \ge 2k^2 = 2(\sqrt{2} - 1)^2$, đạt tại $x = y = \dfrac{\sqrt{2} - 1}{5}$.

**Câu 3.**

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-02-khtn-v2-cau3a.svg' | relative_url }}" alt="Hình vẽ Câu 3 phần 1 và 2 Vòng 2 chuyên KHTN">
<figcaption>Hình vẽ Câu 3 phần 1–2 (Vòng 2).</figcaption>
</figure>

1) Theo Thales: $\dfrac{FL}{EK} = \dfrac{JF}{JK} = \dfrac{HL}{HK}$, suy ra hai tam giác vuông $FLH$ và $EKH$ đồng dạng, dẫn tới $HJ$ là phân giác $\widehat{EHF}$.
2) $\triangle FBL \backsim \triangle ECK$ và $\triangle JFL \backsim \triangle JEK$ suy ra $\dfrac{S_{FBL}}{S_{ECK}} = \dfrac{S_{JFL}}{S_{JEK}} = \dfrac{FB^2}{EC^2} \Rightarrow \dfrac{S_1}{S_2} = \dfrac{BF^2}{CE^2}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-03-khtn-v2-cau3b.svg' | relative_url }}" alt="Hình vẽ Câu 3 phần 3 Vòng 2 chuyên KHTN">
<figcaption>Hình vẽ Câu 3 phần 3 (Vòng 2).</figcaption>
</figure>

3) Gọi $M, N$ là tiếp điểm của $(I)$ với $CA, AB$; $X = BE \cap MN$; $Q = EL \cap FC$; $R = FK \cap BE$. Ta chứng minh được $PD, FC$ cùng đi qua $X$ và $\dfrac{XE}{XB} \cdot \dfrac{XC}{XF} = \dfrac{PE}{PF}$. Áp dụng định lý Menelaus cho $\triangle BLE$ và $\triangle JKL$, kết hợp Thales thu được $\dfrac{QJ}{QE} \cdot \dfrac{RF}{RJ} \cdot \dfrac{PE}{PF} = 1$. Theo định lý Ceva đảo, $JP, ER, FQ$ đồng quy, hay $PJ$ đi qua $D$.

**Câu 4.** Chứng minh bằng quy nạp theo $n$ cho $M_n = \{-2n + 1, \dots, 2n - 1\}$ và tập con $X$ gồm $2n + 1$ phần tử:
- Với $n = 1$: $M_1 = \{-1, 0, 1\}$, $-1 + 0 + 1 = 0$.
- Giả sử đúng với $n$, xét $X \subset M_{n+1}$ có $2n + 3$ phần tử. Nếu $X$ chứa tối đa $2$ số trong $\{-2n - 1, -2n, 2n, 2n + 1\}$ thì $X \cap M_n$ có ít nhất $2n + 1$ phần tử, xong theo quy nạp. Nếu $X$ chứa ít nhất $3$ số trong $4$ số đó, quy về hai trường hợp (a) $\{2n, 2n+1, -2n-1\} \subset X$ hoặc (b) $\{2n, 2n+1, -2n\} \subset X$; ghép cặp phần còn lại và dùng nguyên lý Dirichlet đều chỉ ra bộ ba phần tử phân biệt có tổng bằng $0$. Chọn $n = 1010$ có đpcm.
