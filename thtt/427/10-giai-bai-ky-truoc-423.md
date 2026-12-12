---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 423)"
slug: "10-giai-bai-ky-truoc-423"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 427
month: "01"
year: 2013
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/427/10-giai-bai-ky-truoc-423/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/423

**Đề bài.** Tìm số có năm chữ số đôi một khác nhau $\overline{abcde}$, biết $\overline{abcd} = (5e + 1)^2$.

**Lời giải.**
- Nếu $e \le 6$ thì $(5e + 1)^2 \le 31^2 = 961 < 1000$, loại.
- Nếu $e = 7$ thì $(5 \cdot 7 + 1)^2 = 1296$, suy ra $\overline{abcde} = 12967$ (thỏa mãn).
- Nếu $e = 8$ thì $(5 \cdot 8 + 1)^2 = 1681$ (loại vì lặp chữ số $1$).
- Nếu $e = 9$ thì $(5 \cdot 9 + 1)^2 = 2116$ (loại vì lặp chữ số $1$).

Vậy số cần tìm là $\overline{abcde} = 12967$. $\blacksquare$

*Nhận xét (Việt Hải):* Một số bạn thiếu bước loại $e \le 6$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Ngãi có lời giải đúng, đầy đủ.

## Bài T2/423

**Đề bài.** Tìm các số nguyên dương $x, y, z$ thỏa mãn $x + 3 = 2^y$ và $3x + 1 = 4^z$.

**Lời giải.**
*Cách 1.* Do $x \in \mathbb{Z}^+$ nên $3x + 1 \ge x + 3 \Rightarrow 4^z = 2^{2z} \ge 2^y$. Do đó $4^z \ \vdots \ 2^y$, hay $3x + 1 = 3(x + 3) - 8 \ \vdots \ (x + 3) \Rightarrow x + 3 \in \text{Ư}(8)$. Vì $x + 3 \ge 4$ nên $x + 3 \in \{4; 8\} \Rightarrow x \in \{1; 5\}$.
- Với $x = 1$: $y = 2, z = 1$.
- Với $x = 5$: $y = 3, z = 2$.

*Cách 2.* Từ hệ có $\begin{cases} 3 \cdot 2^y - 2^{2z} = 8 \\ 2^{2z} \ge 2^y \end{cases} \Rightarrow \begin{cases} 2^{2z-y} < 3 \\ 2z - y \ge 0 \end{cases} \Rightarrow 2z - y \in \{0; 1\}$, cũng cho $(x; y; z) \in \{(1; 2; 1), (5; 3; 2)\}$. $\blacksquare$

*Nhận xét (Nguyễn Thị Thanh):* Tuyên dương các bạn ở Vĩnh Phúc, Phú Thọ, Thái Nguyên, Thanh Hóa, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh gửi bài sớm và chặt chẽ.

## Bài T3/423

**Đề bài.** Tìm chữ số tận cùng của $S = 1^1 + 2^2 + 3^3 + \dots + n^n + \dots + 2012^{2012}$.

**Lời giải.** Chia $S$ thành $201$ nhóm $10$ số hạng liên tiếp và nhóm cuối gồm $2$ số hạng:

$$S = (1^1 + \dots + 10^{10}) + (11^{11} + \dots + 20^{20}) + \dots + (2001^{2011} + \dots + 2010^{2010}) + (2011^{2011} + 2012^{2012}).$$

Với $k, n \in \mathbb{N}^*$, $n$ và $n^{4k+1}$ cùng chữ số tận cùng; $3^{4k}, 7^{4k}$ tận cùng là $1$; $2^{4k}$ tận cùng là $6$. Khi đó chữ số tận cùng các số hạng trong mỗi nhóm $10$ số là $0, 1, 3, 4, 5, 6, 6, 6, 7, 9$ (tổng tận cùng bằng $7$).

Mặt khác $2011^{2011}$ tận cùng là $1$, $2012^{2012} = 2012^{4 \cdot 502} \cdot 2012^4$ (hay $2012^{4 \cdot 502} \cdot 2012^4 \equiv 6 \pmod{10}$) tận cùng là $6$. Suy ra chữ số tận cùng của $S$ trùng với chữ số tận cùng của $A = 201 \cdot 7 + 1 + 6$, tức là $4$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Quảng Ngãi, Nghệ An.

## Bài T4/423

**Đề bài.** Cho hàm số $f$ xác định với mọi $x \ne 0$ thỏa mãn $f\left(1 + \dfrac{\sqrt{2}}{x}\right) = \dfrac{(1 + \sqrt{2011})x^2 + 2\sqrt{2}x + 2}{x^2}$. Tính $f(\sqrt{2012} - \sqrt{2011})$.

**Lời giải.**
*Cách 1.* Biến đổi vế phải:

$$f\left(1 + \frac{\sqrt{2}}{x}\right) = 1 + \sqrt{2011} + 2\cdot\frac{\sqrt{2}}{x} + \left(\frac{\sqrt{2}}{x}\right)^2 = \left(1 + \frac{\sqrt{2}}{x}\right)^2 + \sqrt{2011}.$$

Đặt $y = 1 + \dfrac{\sqrt{2}}{x}$ thì $f(y) = y^2 + \sqrt{2011}$. Do đó

$$f(\sqrt{2012} - \sqrt{2011}) = \bigl(\sqrt{2012} - \sqrt{2011}\bigr)^2 + \sqrt{2011} \quad \text{(nguyên bản ghi } (\sqrt{2012 - \sqrt{2011}})^2 + \sqrt{2011} = 2012\text{)}.$$

*Cách 2.* Đặt $y = 1 + \dfrac{\sqrt{2}}{x} \Rightarrow x = \dfrac{\sqrt{2}}{y - 1}$ ($y \ne 1$), thay trực tiếp vào giả thiết cũng rút gọn được $f(y) = y^2 + \sqrt{2011}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Đề bài đã được đính chính ở số 424. Bạn Hoàng Đức Mạnh (Hà Nam) còn đề xuất mở rộng bậc ba tương tự cho kết quả $2012$. Tuyên dương nhiều bạn ở Hà Nội, Phú Thọ, Hải Dương, Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh, Phú Yên.

## Bài T5/423

**Đề bài.** Tam giác $ABC$ nội tiếp $(O)$. Hai tiếp tuyến tại $B$ và $C$ cắt nhau tại $T$. Đường thẳng qua $T$ song song với $BC$ cắt $AB, AC$ tại $B_1, C_1$. Chứng minh $\widehat{B_1OC_1}$ là góc nhọn.

**Lời giải.** Do hai tiếp tuyến tại $B, C$ cắt nhau nên $\widehat{BAC} \ne 90^\circ$. Xét trường hợp $\widehat{BAC} < 90^\circ$ (trường hợp $\widehat{BAC} > 90^\circ$ tương tự).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-10-t5-423.svg' | relative_url }}" alt="Hình vẽ Bài T5/423">
  <figcaption>Hình vẽ Bài T5/423</figcaption>
</figure>

Ta có $\widehat{TBB_1} = \widehat{ACB} = \widehat{CC_1T}$ (1) và tương tự $\widehat{TB_1B} = \widehat{TCC_1}$ (2). Từ (1) và (2) suy ra $\triangle TBB_1 \backsim \triangle TC_1C$ (g.g), nên $TB_1 \cdot TC_1 = TB \cdot TC = TB^2$ (3).

Vì $\widehat{OBT} = 90^\circ$ nên $BT < OT$, tồn tại điểm $D$ trên đoạn $OT$ sao cho $TD = TB$. Từ (3) có $TB_1 \cdot TC_1 = TD^2$ (4). Lại có $OT \perp BC$ và $BC \parallel B_1C_1$ nên $OT \perp B_1C_1$. Kết hợp với (4) suy ra $\triangle DB_1C_1$ vuông tại $D$. Theo tính chất góc ngoài tam giác: $\widehat{B_1OT} < \widehat{B_1DT}$ và $\widehat{C_1OT} < \widehat{C_1DT}$, cộng lại được $\widehat{B_1OC_1} < \widehat{B_1DC_1} = 90^\circ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán có nguồn gốc từ IMO 1998. Tuyên dương các bạn ở Vĩnh Phúc, Thanh Hóa, TP. Hồ Chí Minh.

## Bài T6/423

**Đề bài.** Dựng ra ngoài tam giác $ABC$ các tam giác đều $ABC_1, BCA_1, CAB_1$ có trọng tâm $G_1, G_2, G_3$, và dựng vào trong các tam giác đều $ABC_2, BCA_2, CAB_2$ có trọng tâm $G_4, G_5, G_6$. Chứng minh trọng tâm $\triangle G_1G_2G_3$ trùng trọng tâm $\triangle G_4G_5G_6$.

**Lời giải.** Gọi $G'$ và $G$ là trọng tâm $\triangle ABC$ và $\triangle G_1G_2G_3$. Khi đó

$$3\overrightarrow{GG'} + \overrightarrow{AG_1} + \overrightarrow{BG_2} + \overrightarrow{CG_3} = \vec{0}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-10-t6-423.svg' | relative_url }}" alt="Hình vẽ Bài T6/423">
  <figcaption>Hình vẽ Bài T6/423</figcaption>
</figure>

Qua $A$ kẻ đường thẳng song song $BG_1$ cắt $C_1G_1$ tại $I$. Vì $\triangle ABC_1$ đều nên $AG_1 = AI = BI = BG_1 = \dfrac{2}{3}AB\cos 30^\circ$, tức $\dfrac{BI}{AB} = \dfrac{\sqrt{3}}{3} = \dfrac{BG_2}{BC}$. Do đó $\triangle ABC \backsim \triangle IBG_2$ (c.g.c), suy ra $\dfrac{IG_2}{AC} = \dfrac{\sqrt{3}}{3} = \dfrac{CG_3}{AC} \Rightarrow IG_2 = CG_3$. Tương tự $IG_3 = CG_2$, nên $IG_3CG_2$ là hình bình hành, suy ra $\overrightarrow{IG_2} = -\overrightarrow{CG_3}$.

Vì $AIBG_1$ là hình thoi nên $\overrightarrow{AG_1} + \overrightarrow{BG_2} + \overrightarrow{CG_3} = \overrightarrow{IB} + \overrightarrow{BG_2} + \overrightarrow{CG_3} = \overrightarrow{IG_2} + \overrightarrow{CG_3} = \vec{0}$ (2).

Từ (1) và (2) suy ra $\overrightarrow{GG'} = \vec{0} \Rightarrow G \equiv G'$. Tương tự trọng tâm $\triangle G_4G_5G_6$ cũng trùng $G'$. Vậy hai trọng tâm trùng nhau. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn vận dụng Định lí Con nhím. Tuyên dương các bạn có lời giải gọn từ Hà Nội, Vĩnh Phúc, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên - Huế, Quảng Ngãi, Bình Định, Đồng Tháp, Lâm Đồng, Hậu Giang, Bến Tre, TP. Hồ Chí Minh, Đồng Nai.

## Bài T7/423

**Đề bài.** Giải phương trình $3^{3^x} + 3^x = \log_3(2^x + x) + 2^x + 3^{2^x + x}$.

**Lời giải.** Phương trình tương đương với

$$3^{3^x} + 3^x + \log_3(3^x) = 3^{2^x + x} + 2^x + x + \log_3(2^x + x).$$

Xét $f(t) = 3^t + t + \log_3 t$ ($t > 0$) có $f'(t) = 3^t\ln 3 + 1 + \dfrac{1}{t\ln 3} > 0$, nên $f$ đồng biến trên $(0; +\infty)$. Do đó PT tương đương $3^x = 2^x + x \Leftrightarrow 3^x - 2^x - x = 0$ (1).

Xét $g(x) = 3^x - 2^x - x$, có $g'(x) = 3^x\ln 3 - 2^x\ln 2 - 1 = 0 \Leftrightarrow h(x) = \ln 3 - \left(\dfrac{2}{3}\right)^x\ln 2 - \left(\dfrac{1}{3}\right)^x = 0$. Do $h(x)$ liên tục và đồng biến trên $\mathbb{R}$, $h(x) = 0$ có tối đa $1$ nghiệm, suy ra PT (1) có tối đa $2$ nghiệm. Thử trực tiếp thấy $x = 0$ và $x = 1$ thỏa mãn. Vậy $S = \{0; 1\}$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn ở Vĩnh Phúc, Đắk Lắk, Phú Thọ, Nghệ An, Hà Tĩnh, Hà Nội.

## Bài T8/423

**Đề bài.** Cho tam giác nhọn $ABC$. Chứng minh rằng

$$\sqrt{\frac{\cos A\cos B}{\cos C}} + \sqrt{\frac{\cos B\cos C}{\cos A}} + \sqrt{\frac{\cos C\cos A}{\cos B}} > 2.$$

**Lời giải.** Từ $\sin C = \sin(A + B) = \sin A\cos B + \sin B\cos A \Rightarrow \tan C\cos C = \cos A\cos B(\tan A + \tan B) \Rightarrow \dfrac{\cos A\cos B}{\cos C} = \dfrac{\tan C}{\tan A + \tan B}$. Đặt $x = \tan A, y = \tan B, z = \tan C > 0$, BĐT trở thành

$$\sqrt{\frac{x}{y + z}} + \sqrt{\frac{y}{z + x}} + \sqrt{\frac{z}{x + y}} > 2.$$

Theo BĐT AM-GM: $\sqrt{\dfrac{x}{y + z}} = \dfrac{2x}{2\sqrt{x(y + z)}} \ge \dfrac{2x}{x + y + z}$. Cộng ba BĐT tương tự ta được tổng $\ge 2$. Đẳng thức đòi hỏi $x = y + z, y = z + x, z = x + y \Leftrightarrow x = y = z = 0$ (vô lí). Vậy BĐT nghiêm ngặt đúng. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương các bạn ở Vĩnh Phúc, Nghệ An, Hà Tĩnh, Đồng Nai, Long An.

## Bài T9/423

**Đề bài.** Tìm số nguyên dương $n \ge 3$ lớn nhất sao cho tồn tại dãy nguyên dương $a_1, a_2, \dots, a_n$ thỏa mãn

$$a_{k+1} + 1 = \frac{a_k^2 + 1}{a_{k-1} + 1}, \quad k \in \{2, 3, \dots, n - 1\}. \tag{1}$$

**Lời giải.** Ta chứng minh $n \le 4$. Giả sử tồn tại dãy $a_1, a_2, a_3, a_4, a_5$ thỏa (1), tức

$$\begin{cases} a_2^2 + 1 = (a_1 + 1)(a_3 + 1) & (2) \\ a_3^2 + 1 = (a_2 + 1)(a_4 + 1) & (3) \\ a_4^2 + 1 = (a_3 + 1)(a_5 + 1). & (4) \end{cases}$$

Xét đồng dư modulo $4$, suy ra $a_1, a_2, a_3, a_4, a_5$ đều chẵn. Từ (2) và (3) có $a_3^2 + 1 \ \vdots \ (a_2 + 1)$ và $a_2^2 + 1 \ \vdots \ (a_3 + 1)$, suy ra $a_2^2 + a_3^2$ chia hết cho cả $a_2 + 1$ và $a_3 + 1$.

Gọi $d = \gcd(a_2 + 1, a_3 + 1)$ thì $d$ lẻ và $d \mid \bigl(a_3^2 + 1 + a_2^2 + 1 - (a_2^2 + a_3^2)\bigr) = 2 \Rightarrow d = 1$. Do đó tồn tại $k \in \mathbb{N}^*$ sao cho

$$a_2^2 + a_3^2 = k(a_2 + 1)(a_3 + 1). \tag{7}$$

Chọn cặp số chẵn $(\hat{a}_2, \hat{a}_3)$ thỏa (7) với $\hat{a}_2 \ge \hat{a}_3$ và $\hat{a}_2 + \hat{a}_3$ nhỏ nhất. Phương trình bậc hai $x^2 - k(\hat{a}_3 + 1)x + \hat{a}_3^2 - k(\hat{a}_3 + 1) = 0$ có hai nghiệm $\hat{a}_2, \hat{a}_2' \ne 0$. Ta có $(\hat{a}_2 + 1)(\hat{a}_2' + 1) = \hat{a}_3^2 + 1$, suy ra $\hat{a}_2'$ chẵn dương và cặp $(\hat{a}_2', \hat{a}_3)$ cũng thỏa (7). Theo Viète:

$$\hat{a}_2' + 1 = \frac{\hat{a}_3^2 + 1}{\hat{a}_2 + 1} \le \frac{\hat{a}_3^2 + 1}{\hat{a}_3 + 1} < \hat{a}_3 + 1 \le \hat{a}_2 + 1 \Rightarrow \hat{a}_2' < \hat{a}_2,$$

mâu thuẫn với tính nhỏ nhất của $\hat{a}_2 + \hat{a}_3$. Vậy $n \le 4$.

Với $n = 4$, bộ số $a_1 = 4, a_2 = 33, a_3 = 217, a_4 = 1384$ thỏa mãn. Vậy $n_{\max} = 4$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Nhiều bạn sử dụng phương pháp bước nhảy Viète (phương pháp "gen"). Tuyên dương các bạn ở Hà Tĩnh, Thừa Thiên - Huế, Nam Định, Nghệ An, Phú Yên, Thái Bình, Vĩnh Phúc.

## Bài T10/423

**Đề bài.** Cho số nguyên tố $p > 3$ và số nguyên dương $n$ sao cho $p - 1, p, n, n + 1$ đôi một không có ước chung lớn hơn $2$. Chứng minh phương trình $x^{p-1} + x^{p-2} + \dots + x + 2 = y^{n+1}$ (1) không có nghiệm nguyên dương $x, y$.

**Lời giải.** Giả sử tồn tại nghiệm nguyên dương $(x, y)$.

- *Trường hợp 1:* $x = 1$. Khi đó $p + 1 = y^{n+1} \Rightarrow p = (y - 1)(y^n + \dots + y + 1)$. Vì $p$ nguyên tố nên $y - 1 = 1 \Rightarrow y = 2$ và $p = 2^{n+1} - 1$ (2). Gọi $h = \text{ord}_p(2)$; vì $p > 3$ nên $h \ge 3$. Từ (2) và định lí Fermat nhỏ có $h \mid (n + 1)$ và $h \mid (p - 1)$, mâu thuẫn với $\gcd(n + 1, p - 1) \le 2$.
- *Trường hợp 2:* $x > 1$. Từ (1) suy ra $\dfrac{x^p - 1}{x - 1} = (y - 1)(y^n + \dots + y + 1)$ (3). Mọi ước nguyên tố $q$ của $\dfrac{x^p - 1}{x - 1}$ đều thỏa $q = p$ hoặc $q \equiv 1 \pmod p$. Do đó cả $y - 1$ và $y^n + \dots + y + 1$ đều chia hết cho $p$ hoặc đồng dư $1 \pmod p$.
  - *Trường hợp 2a:* $y - 1 \equiv 0 \pmod p \Rightarrow y^n + \dots + 1 \equiv n + 1 \pmod p$. Nhưng $p \nmid (n + 1)$ (vì $\gcd(n + 1, p) \le 2$) và $n + 1 \not\equiv 1 \pmod p$ (vì $\gcd(n, p) \le 2$), vô lí.
  - *Trường hợp 2b:* $y - 1 \equiv 1 \pmod p \Rightarrow y \equiv 2 \pmod p \Rightarrow y^n + \dots + 1 \equiv 2^{n+1} - 1 \pmod p$. Ta có $2^{n+1} - 1 \not\equiv 0 \pmod p$ (vì $\gcd(n + 1, p - 1) \le 2$) và $2^{n+1} - 1 \not\equiv 1 \pmod p$ (vì $\gcd(n, p - 1) \le 2$), vô lí.

Vậy phương trình (1) vô nghiệm nguyên dương. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Bài toán số học hay, khó; tòa soạn xin lỗi vì sơ suất nhỏ ở bản in đề cũ.

## Bài T11/423

**Đề bài.** Giải hệ phương trình

$$\begin{cases} \sqrt{5x^2 + 2xy + 2y^2} + \sqrt{2x^2 + 2xy + 5y^2} = 3(x + y) \\ \sqrt{2x + y + 1} + 2\sqrt[3]{7x + 12y + 8} = 2xy + y + 5. \end{cases}$$

**Lời giải.** Điều kiện: $2x + y + 1 \ge 0$. Với PT thứ nhất, đánh giá:

$$\sqrt{(2x + y)^2 + (x - y)^2} + \sqrt{(x + 2y)^2 + (x - y)^2} \ge |2x + y| + |x + 2y| \ge |3x + 3y| \ge 3(x + y).$$

Đẳng thức xảy ra khi và chỉ khi $x - y = 0$ và $2x + y \ge 0, x + 2y \ge 0 \Leftrightarrow x = y \ge 0$. Thế $y = x$ vào PT thứ hai:

$$\sqrt{3x + 1} + 2\sqrt[3]{19x + 8} = 2x^2 + x + 5$$

$$\Leftrightarrow 2(x^2 - x) + \bigl((x + 1) - \sqrt{3x + 1}\bigr) + 2\bigl((x + 2) - \sqrt[3]{19x + 8}\bigr) = 0$$

$$\Leftrightarrow (x^2 - x)\left[2 + \frac{1}{x + 1 + \sqrt{3x + 1}} + \frac{2x + 14}{(x + 2)^2 + (x + 2)\sqrt[3]{19x + 8} + \sqrt[3]{(19x + 8)^2}}\right] = 0.$$

Vì $x \ge 0$ nên biểu thức trong ngoặc vuông dương, suy ra $x^2 - x = 0 \Leftrightarrow x = 0$ hoặc $x = 1$. Vậy hệ có nghiệm $(0; 0)$ và $(1; 1)$. $\blacksquare$

*Nhận xét (Tạ Ngọc Trí):* Trong 160 bài gửi về có 159 bài tìm đúng hai nghiệm; tuyên dương các bạn có lời giải gọn từ Hòa Bình, Bắc Ninh, Hưng Yên, Phú Thọ, Thái Nguyên, Vĩnh Phúc, Thái Bình, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Đồng Nai, Lâm Đồng, Bà Rịa - Vũng Tàu, TP. Hồ Chí Minh, Long An, Cà Mau.

## Bài T12/423

**Đề bài.** Cho tam giác $ABC$ nội tiếp $(O)$ với tâm nội tiếp $I$. Các tia $AI, BI, CI$ cắt lại $(O)$ tại $A', B', C'$. $A'C', A'B'$ cắt $BC$ tại $M, N$; $B'A', B'C'$ cắt $CA$ tại $P, Q$; $C'B', C'A'$ cắt $AB$ tại $R, S$. Chứng minh $\dfrac{2}{3}S_{ABC} \le S_{MNPQRS} \le \dfrac{2}{3}S_{A'B'C'}$.

**Lời giải.** Sử dụng các bổ đề cơ bản cho tam giác $ABC$:
- *Bổ đề 1:* $\sum \tan\dfrac{A}{2} \ge \sqrt{3}$ và $\prod \cot\dfrac{A}{2} \le 3\sqrt{3}$.
- *Bổ đề 2:* $\dfrac{MN}{BC} = \dfrac{a}{\sum a}$, $\dfrac{NP}{CA} = \dfrac{b}{\sum a}$ (tức $\dfrac{PQ}{CA} = \dfrac{b}{\sum a}$, $\dfrac{RS}{AB} = \dfrac{c}{\sum a}$).
- *Bổ đề 3:* $\sum x^2 \ge \dfrac{1}{3}(\sum x)^2$.
- *Bổ đề 4:* $\sum \sin^2\dfrac{A}{2} \ge \dfrac{3}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-10-t12-423.svg' | relative_url }}" alt="Hình vẽ Bài T12/423">
  <figcaption>Hình vẽ Bài T12/423</figcaption>
</figure>

*Phần 1.* Chứng minh $S_{MNPQRS} \ge \dfrac{2}{3}S_{ABC}$. Ta có $\dfrac{AR}{BR} = \dfrac{\sin\frac{B}{2}}{\sin\left(A + \frac{B}{2}\right)} \Rightarrow \dfrac{AR}{AB} = \dfrac{\sin\frac{B}{2}}{2\cos\frac{C}{2}\cos\frac{A}{2}}$, tương tự $\dfrac{AQ}{AC} = \dfrac{\sin\frac{C}{2}}{2\cos\frac{B}{2}\cos\frac{A}{2}}$. Do đó

$$\frac{AR}{AB}\cdot\frac{AQ}{AC} = \frac{1}{4}\tan\frac{B}{2}\tan\frac{C}{2}\left(1 + \tan^2\frac{A}{2}\right).$$

BĐT cần chứng minh tương đương $\sum \dfrac{S_{ARQ}}{S_{ABC}} \le \dfrac{1}{3}$? *(Lưu ý: $S_{MNPQRS} = S_{ABC} - \sum S_{ARQ}$, và trong nguyên bản tạp chí viết theo dấu tương đương dẫn tới $3\sum\tan\frac{A}{2} \ge \prod\cot\frac{A}{2}$, đúng theo Bổ đề 1).* Đẳng thức khi $\triangle ABC$ đều.

*Phần 2.* Chứng minh $S_{MNPQRS} \le \dfrac{2}{3}S_{A'B'C'}$. Do $\triangle A'MN \backsim \triangle A'B'C'$, theo Bổ đề 2 và định lí sin:

$$\frac{S_{A'MN}}{S_{A'B'C'}} = \frac{MN^2}{BC^2}\cdot\frac{BC^2}{B'C'^2} = \frac{a^2}{(\sum a)^2}\cdot\frac{\sin^2 A}{\sin^2\frac{B+C}{2}} = \frac{4a^2\sin^2\frac{A}{2}}{(\sum a)^2}.$$

BĐT tương đương $\sum \dfrac{S_{A'MN}}{S_{A'B'C'}} \ge \dfrac{1}{3} \Leftrightarrow \sum a^2\sin^2\dfrac{A}{2} \ge \dfrac{1}{12}(\sum a)^2$ (2). Giả sử $a \ge b \ge c \Rightarrow \sin\dfrac{A}{2} \ge \sin\dfrac{B}{2} \ge \sin\dfrac{C}{2}$; dùng BĐT Chebyshev cùng Bổ đề 3 và 4 suy ra (2) đúng. Đẳng thức khi $\triangle ABC$ đều. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Có thể chứng minh vế trái không dùng lượng giác (xem THTT số 176, tr. 8). Tuyên dương các bạn ở Thái Bình, Nam Định, Quảng Bình, Lâm Đồng, Long An, Bến Tre.

## Bài L1/423

**Đề bài.** Điện năng truyền tải một pha từ trạm phát đến khu tái định cư. Khi điện áp nơi phát tăng từ $U$ lên $2U$, số hộ dân được cung cấp đủ điện tăng từ $120$ lên $144$ (công suất nguồn $P$, hệ số công suất $\cos\varphi$ và công suất tiêu thụ $P_0$ của mỗi hộ không đổi, chỉ tính hao phí đường dây). Hỏi khi điện áp là $4U$ thì cung cấp đủ cho bao nhiêu hộ?

**Lời giải.** Ta có hệ phương trình công suất:

$$\begin{cases} P = 120P_0 + \dfrac{P^2R}{U^2\cos^2\varphi} & (1) \\[6pt] P = 144P_0 + \dfrac{P^2R}{4U^2\cos^2\varphi} & (2) \\[6pt] P = nP_0 + \dfrac{P^2R}{16U^2\cos^2\varphi}. & (3) \end{cases}$$

Từ (1), (2), (3) giải ra $n = 150$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Đây là câu trắc nghiệm Đề thi ĐH–CĐ năm 2012. Tuyên dương các bạn ở Hưng Yên, Nghệ An, Hà Nội, Thái Bình, Bắc Ninh, Thanh Hóa, Hà Tĩnh.

## Bài L2/423

**Đề bài.** Ba ngôi sao giống nhau khối lượng $M$ nằm ở ba đỉnh tam giác đều cạnh $d$. Tìm tốc độ chuyển động của mỗi ngôi sao để cả ba cùng quay trên đường tròn ngoại tiếp dưới tác dụng của lực hấp dẫn lẫn nhau mà vẫn giữ nguyên tam giác đều.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-10-l2-423.svg' | relative_url }}" alt="Hình vẽ Bài L2/423 — Hệ ba ngôi sao">
  <figcaption>Hình vẽ Bài L2/423</figcaption>
</figure>

Xét ngôi sao $A$: lực hấp dẫn do $B$ và $C$ tác dụng có độ lớn $F_{AB} = F_{AC} = \dfrac{GM^2}{d^2}$. Hợp lực $\vec{F}_A = \vec{F}_{AB} + \vec{F}_{AC}$ hướng vào tâm $O$ với độ lớn $F_A = F_{AB}\sqrt{3} = \dfrac{GM^2\sqrt{3}}{d^2}$.

Gia tốc hướng tâm của ngôi sao $A$ là $a_{\text{ht}} = \dfrac{F_A}{M} = \dfrac{GM\sqrt{3}}{d^2}$. Mặt khác $a_{\text{ht}} = \dfrac{v_A^2}{R}$ với $R = \dfrac{d}{\sqrt{3}}$, suy ra

$$v_A = v_B = v_C = \sqrt{\frac{GM}{d}}. \quad \blacksquare$$

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương các bạn ở Quảng Ngãi, Tiền Giang, Đồng Tháp, Thái Nguyên, Nam Định.
