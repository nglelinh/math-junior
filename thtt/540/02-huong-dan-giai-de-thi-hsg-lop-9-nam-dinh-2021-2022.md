---
layout: thtt_article
title: "Hướng dẫn giải đề thi chọn học sinh giỏi cấp tỉnh, lớp 9, tỉnh Nam Định, năm học 2021–2022"
slug: "02-huong-dan-giai-de-thi-hsg-lop-9-nam-dinh-2021-2022"
section: "Đề thi & Lời giải"
author: "Trần Xuân Đáng giới thiệu"
issue: 540
month: 6
year: 2022
magazine_pages: "6–10"
pages: "6–10"
lang: vi
permalink: /thtt/540/02-huong-dan-giai-de-thi-hsg-lop-9-nam-dinh-2021-2022/
---

**Câu 1.**
1) Cho $m, n$ là các số tự nhiên thỏa mãn $\sqrt{2 + \sqrt{3}} + \sqrt{3 - \sqrt{5}} = \dfrac{\sqrt{m} + \sqrt{n}}{2}$. Tính tổng $m + n$.
2) Chứng minh rằng với mọi số dương $a, b$ thay đổi thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} = \dfrac{1}{1000}$ ta luôn có $\sqrt{a - 1000} + \sqrt{b - 1000} = \sqrt{a + b}$.

**Lời giải.**
1) Ta có:
$$\sqrt{2 + \sqrt{3}} + \sqrt{3 - \sqrt{5}} = \frac{\sqrt{8 + 4\sqrt{3}} + \sqrt{12 - 4\sqrt{5}}}{2} = \frac{\sqrt{(\sqrt{6} + \sqrt{2})^2} + \sqrt{(\sqrt{10} - \sqrt{2})^2}}{2} = \frac{\sqrt{6} + \sqrt{10}}{2}.$$
Từ $\sqrt{m} + \sqrt{n} = \sqrt{6} + \sqrt{10}$ với $m, n \in \mathbb{N}$, bình phương hai vế và xét tính hữu tỷ của $\sqrt{60}$ suy ra $(m; n) \in \{(6; 10), (10; 6)\}$, nên $m + n = 16$.

2) Từ giả thiết có $1000 = \dfrac{ab}{a + b}$. Suy ra:
$$\sqrt{a - 1000} + \sqrt{b - 1000} = \sqrt{\frac{a^2}{a + b}} + \sqrt{\frac{b^2}{a + b}} = \frac{a + b}{\sqrt{a + b}} = \sqrt{a + b}.$$

**Câu 2.**
1) Cho phương trình $\left(m + \sqrt{2x^2 + 4x + 3}\right)(x^2 + 2x + m)(|x + 1| - m - 1) = 0$.
   a) Giải phương trình với $m = -1$.
   b) Tìm $m$ để phương trình có đúng ba nghiệm phân biệt.
2) Giải hệ phương trình
$$\begin{cases} \sqrt{9(x - 1)y} = y\left(2 + \sqrt{\dfrac{y}{x - 1}}\right) \quad (1) \\ y^2 + xy - 5x + 7 = 0 \quad (2). \end{cases}$$

**Lời giải.**
1) a) Với $m = -1$:
$$\left(\sqrt{2x^2 + 4x + 3} - 1\right)(x^2 + 2x - 1)|x + 1| = 0 \Leftrightarrow x \in \{-1;\ -1 + \sqrt{2};\ -1 - \sqrt{2}\}.$$
   b) Đặt $t = |x + 1| \ge 0$, phương trình trở thành $\left(m + \sqrt{2t^2 + 1}\right)(t^2 + m - 1)(t - m - 1) = 0$ $(*)$.
   Mỗi nghiệm $t > 0$ cho $2$ nghiệm $x$, còn $t = 0$ cho duy nhất $1$ nghiệm $x = -1$. Để phương trình ban đầu có đúng $3$ nghiệm phân biệt (số lẻ), $(*)$ phải có nghiệm $t = 0$, thay vào được $m = -1$ hoặc $m = 1$. Thử lại cả hai đều thỏa mãn. Vậy $m \in \{-1; 1\}$.

2) Điều kiện $x > 1, y \ge 0$.
   - TH1: $y = 0 \Rightarrow x = \dfrac{7}{5}$ (thỏa mãn).
   - TH2: $y > 0$: $(1) \Leftrightarrow 3(x - 1) = \sqrt{y}(2\sqrt{x - 1} + \sqrt{y}) \Leftrightarrow (2\sqrt{x - 1})^2 = (\sqrt{x - 1} + \sqrt{y})^2 \Leftrightarrow \sqrt{x - 1} = \sqrt{y} \Leftrightarrow x = y + 1$. Thay vào $(2)$ được $y^2 - 2y + 1 = 0 \Leftrightarrow y = 1 \Rightarrow x = 2$.
   Vậy nghiệm của hệ là $\left(\dfrac{7}{5}; 0\right)$ và $(2; 1)$.

**Câu 3.**
1) Cho $P(x) = x^3 + 6x^2 + ax + b$ ($a, b \in \mathbb{Q}$) thỏa mãn $P(1 - \sqrt{3}) = 0$. Tính $Q = 18P(3) + 3P(2) + (a - b + 3)^{2022}$.
2) Tìm các cặp số tự nhiên $(m; n)$ thỏa mãn $(2m + 5n + 1)(2^m + n + m^2 + m) = 105$.

**Lời giải.**
1) Từ $P(1 - \sqrt{3}) = 0 \Leftrightarrow (a + 18)\sqrt{3} = a + b + 34$. Vì $a, b \in \mathbb{Q}$ và $\sqrt{3} \notin \mathbb{Q}$ nên $a + 18 = 0$ và $a + b + 34 = 0 \Rightarrow a = -18,\ b = -16$.
   Do đó $P(x) = x^3 + 6x^2 - 18x - 16 \Rightarrow P(2) = -20,\ P(3) = 11$.
   Vậy $Q = 18 \cdot 11 + 3(-20) + (-18 + 16 + 3)^{2022} = 198 - 60 + 1 = 139$.

2) Vì $105$ lẻ nên $2m + 5n + 1$ lẻ $\Rightarrow n$ chẵn. Lại có $2^m + n + m(m + 1)$ lẻ, mà $n$ và $m(m + 1)$ đều chẵn nên $2^m$ lẻ $\Rightarrow m = 0$. Thay $m = 0$ vào phương trình được $(5n + 1)(n + 1) = 105 \Leftrightarrow n = 4$ (nhận) hoặc $n = -\dfrac{26}{5}$ (loại). Vậy $(m; n) = (0; 4)$.

**Câu 4.** *Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Lấy $D$ trong $\triangle AHC$ sao cho $AH$ đi qua trung điểm của $BD$. Gọi $E, F$ là giao điểm của $AH$ với $CD, BD$. Tiếp tuyến từ $E$ đến đường tròn đường kính $CD$ tại $M$ ($A, M$ cùng phía so với $CD$). $N$ là giao điểm thứ hai của $BD$ với đường tròn đường kính $CD$. Chứng minh:*
1) *$ABCN$ nội tiếp và $\widehat{ANB} + \widehat{CAH} = 90^\circ$.*
2) *$\triangle EMD \sim \triangle ECM$ và $\dfrac{MD \cdot AB}{MC} = \sqrt{\dfrac{ED \cdot BF \cdot BN}{EC}}$.*
3) *$A, M, N$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/figures/fig-02-cau4.svg' | relative_url }}" alt="Hình vẽ Câu 4 Đề thi HSG lớp 9 Nam Định 2021-2022">
</figure>

**Lời giải.**
1) $\widehat{BAC} = \widehat{BNC} = 90^\circ \Rightarrow ABCN$ nội tiếp đường tròn đường kính $BC$. Suy ra $\widehat{ANB} = \widehat{ACB} = \widehat{ACH}$, nên $\widehat{ANB} + \widehat{CAH} = \widehat{ACH} + \widehat{CAH} = 90^\circ$.
2) $\triangle EMD \sim \triangle ECM\text{ (g.g)} \Rightarrow \dfrac{EM}{EC} = \dfrac{ED}{EM} = \dfrac{MD}{CM} \Rightarrow \dfrac{MD^2}{MC^2} = \dfrac{ED}{EC}$ $(4)$.
   Lại có $\triangle BHF \sim \triangle BNC \Rightarrow BH \cdot BC = BF \cdot BN \Rightarrow AB^2 = BF \cdot BN$ $(5)$. Nhân $(4)$ và $(5)$ rồi lấy căn ta được đpcm.
3) Gọi $K$ là giao điểm thứ hai của $BC$ với đường tròn đường kính $CD \Rightarrow AH \parallel DK$. Do $FB = FD$ nên $HB = HK$. Suy ra $\dfrac{AB^2}{AC^2} = \dfrac{HB}{HC} = \dfrac{HK}{HC} = \dfrac{ED}{EC} = \dfrac{MD^2}{MC^2} \Rightarrow \dfrac{AB}{AC} = \dfrac{MD}{MC}$.
   Kết hợp $\widehat{BAC} = \widehat{DMC} = 90^\circ \Rightarrow \triangle ACB \sim \triangle MCD \Rightarrow \widehat{ECM} = \widehat{BCA} = \widehat{BNA}$. Mặt khác $\widehat{ECM} = \widehat{BNM}$, nên $\widehat{BNA} = \widehat{BNM}$, suy ra $A, M, N$ thẳng hàng.

**Câu 5.**
1) Trên mặt bàn có $2021$ đồng xu ngửa mặt xanh. Mỗi lượt đổi mặt $10$ đồng xu. Hỏi sau $2022$ lượt có thể đưa tất cả về mặt đỏ hay không?
2) Cho tam giác $ABC$ có ba cạnh $a, b, c$ thỏa mãn $c + 2b = abc$. Tìm GTNN của $P = \dfrac{3}{b + c - a} + \dfrac{5}{a + c - b} + \dfrac{4}{a + b - c}$.

**Lời giải.**
1) Nếu ở một lượt có $x$ đồng xu xanh lật sang đỏ và $10 - x$ đồng xu đỏ lật sang xanh thì số đồng xu xanh thay đổi một lượng $(10 - x) - x = 10 - 2x$ (số chẵn). Ban đầu có $2021$ (số lẻ) đồng xu xanh nên sau mọi lượt chơi, số đồng xu xanh luôn là số lẻ, không thể bằng $0$. Vậy không thể đạt được.
2) Dùng $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ cho:
$$P = \left(\frac{1}{b + c - a} + \frac{1}{a + b - c}\right) + 2\left(\frac{1}{b + c - a} + \frac{1}{a + c - b}\right) + 3\left(\frac{1}{a + c - b} + \frac{1}{a + b - c}\right)$$
$$\ge \frac{2}{b} + \frac{4}{c} + \frac{6}{a} = 2\left(\frac{1}{b} + \frac{2}{c} + \frac{3}{a}\right) = 2\left(a + \frac{3}{a}\right) \ge 4\sqrt{3}.$$
Vậy $\min P = 4\sqrt{3}$ khi $a = b = c = \sqrt{3}$.

*TRẦN XUÂN ĐÁNG (TP. Nam Định) giới thiệu*
