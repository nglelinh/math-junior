---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 396)"
slug: "11-giai-bai-ky-truoc-396"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 400
month: "10"
year: 2010
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/400/11-giai-bai-ky-truoc-396/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/photos/header-gbkt.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

*LTS.* Bắt đầu từ số 400, tháng 10 năm 2010, những bạn học sinh được nêu tên trên Tạp chí sẽ nhận được báo biếu (phối hợp giữa ACER Việt Nam, BCĐ Phong trào thi đua *"Xây dựng trường học thân thiện, học sinh tích cực"* và Tạp chí Toán học & Tuổi trẻ).

### Bài T1/396

*Viết các số chính phương liên tiếp $1^2, 2^2, \dots, 2010^2$ liền nhau ta được số $A = 14916\dots 4040100$. Nếu đặt dấu "$+$" vào giữa hai chữ số nào đó của số $A$ thì được tổng của hai số $B$ và $C$. Hỏi $B + C$ có chia hết cho $9$ không? Vì sao?*

**Lời giải.**
- Ta thấy số $A = 14916\dots 4040100$ và số $B + C$ có tổng các chữ số bằng nhau nên khi chia cho $9$ có số dư bằng nhau. Tương tự, số $A$ và số $S = 1^2 + 2^2 + 3^2 + \dots + 2010^2$ khi chia cho $9$ cũng có số dư bằng nhau.
- Ta cần tìm số dư của tổng $S = 1^2 + 2^2 + 3^2 + \dots + 2010^2$ khi chia cho $9$. Xét tổng ba số:
  $$(3k)^2 + (3k + 1)^2 + (3k + 2)^2 = 27k^2 + 18k + 5 = 9(3k^2 + 2k) + 5 \quad (k \in \mathbb{N}).$$
  Ta thấy số dư của tổng trên khi chia cho $9$ là $5$, mà trong $S$ có $670$ tổng ba số như thế, nên khi chia cho $9$ thì $S$ có dạng $9m + 5 \times 670 = 9m + 3350 = 9n + 2$ ($m, n \in \mathbb{N}$).
- Vậy số $A$ và $B + C$ khi chia cho $9$ đều có số dư bằng $2$ nên $B + C$ không chia hết cho $9$. $\square$

*Nhận xét.* Một số bạn dùng công thức $S = \dfrac{2010 \cdot 2011 \cdot 4021}{6} = 335 \cdot 2011 \cdot 4021 = (9k + 2)(9m + 4)(9n + 7) = 9t + 2$. Tuyên dương các bạn có lời giải đúng từ Vĩnh Phúc, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh. *(VIỆT HẢI)*

### Bài T2/396

*Cho tam giác $ABC$, đường cao $AH$ thỏa mãn $BC = AH\sqrt{2}$. Tính số đo góc $\widehat{ACB}$ biết rằng $\widehat{ABC} = 67^\circ 30'$.*

**Lời giải.** *(Theo bạn Nguyễn Thị Kiều Duyên, 6A, THCS Hành Đức, Nghĩa Hành, Quảng Ngãi).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-t2-396.svg' | relative_url }}" alt="Hình vẽ Bài T2/396">
  <figcaption>Hình vẽ Bài T2/396</figcaption>
</figure>

Dựng tam giác vuông cân $ADH$ ($D$ và $C$ thuộc hai nửa mặt phẳng đối nhau có bờ $AH$), $DH$ cắt $AB$ tại $I$, ta có

$$\widehat{BHI} = \widehat{IDA} = 45^\circ \text{ (so le trong)} \Rightarrow \widehat{BIH} = \widehat{DIA} = 67^\circ 30', \quad \widehat{DAI} = \widehat{ABH} = 67^\circ 30'.$$

Suy ra hai tam giác $DAI$ và $IBH$ cân lần lượt tại $D$ và $H$ nên $DA = DI = AH$, $HB = IH$ $(1)$.

Mặt khác $DH = AH\sqrt{2} = BC$ $(2)$. Từ $(1)$ và $(2)$ suy ra $HC = DI = DA = AH$.

Vậy tam giác $HAC$ vuông cân tại $H$, do đó $\widehat{ACB} = 45^\circ$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Ninh Bình, Hà Tĩnh, Quảng Ngãi. *(NGUYỄN XUÂN BÌNH)*

### Bài T3/396

*Cho $n_1, n_2, \dots, n_m$ là các số tự nhiên thỏa mãn $n_1 > n_2 > \dots > n_m$. Với $n$ là số tự nhiên, ta đặt $P_n = 2(3^n + 3^{n_1} + 3^{n_2} + \dots + 3^{n_m})$. Có tồn tại hay không số tự nhiên $n$ với $n > n_1$ để $P_n$ là một số chính phương?*

**Lời giải.** Ta chứng minh được các nhận xét sau:
1) Nếu $m, n$ là hai số chính phương và $m \mathrel{\vdots} n$ thì $\dfrac{m}{n}$ là số chính phương.
2) Một số chính phương khi chia cho $3$ có số dư là $0$ hoặc $1$.
3) Một số chính phương chia hết cho $3$ thì chia hết cho $9$.

Bây giờ, giả sử tồn tại số tự nhiên $n$ với $n > n_1 > n_2 > \dots > n_m$ để $P_n$ là số chính phương. Xét hai trường hợp:

a) $n_m = 2k, k \in \mathbb{N}$. Khi đó

$$P_n = 2 \cdot 3^{2k}\left(3^{n - 2k} + 3^{n_1 - 2k} + \dots + 1\right) \Rightarrow \frac{P_n}{3^{2k}} = 2\left(3^{n - 2k} + 3^{n_1 - 2k} + \dots + 1\right) \qquad (*)$$

Vì $P_n$ và $3^{2k}$ là hai số chính phương và $P_n \mathrel{\vdots} 3^{2k}$, nên theo nhận xét 1) thì $\dfrac{P_n}{3^{2k}}$ là số chính phương. Nhưng từ $(*)$ ta thấy $\dfrac{P_n}{3^{2k}}$ chia cho $3$ dư $2$, mâu thuẫn với nhận xét 2).

b) $n_m = 2k + 1, k \in \mathbb{N}$. Ta có

$$\frac{P_n}{3^{2k}} = 2 \cdot 3\left(3^{n - 2k - 1} + 3^{n_1 - 2k - 1} + \dots + 1\right) \qquad (**)$$

Tương tự $\dfrac{P_n}{3^{2k}}$ là số chính phương và chia hết cho $3$ nên phải chia hết cho $9$. Từ $(**)$ suy ra $3^{n - 2k - 1} + 3^{n_1 - 2k - 1} + \dots + 1$ chia hết cho $3$, vô lí vì tổng này chia $3$ dư $1$.

*Kết luận.* Không tồn tại số tự nhiên $n$ với $n > n_1$ để $P_n$ là số chính phương. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Nghệ An. *(TRẦN HỮU NAM)*

### Bài T4/396

*Cho các số thực $x, y, z$ thỏa mãn $\begin{cases} x \ge 2, y \ge 9, z \ge 1945 \\ x + y + z = 2010. \end{cases}$ Tìm giá trị lớn nhất của tích $xyz$.*

**Lời giải.** Từ điều kiện ta có $y < 2010 - z \le 2010 - 1945 < 1945$ và $z \ge 1945$. Suy ra $(1945 - y)(1945 - z) \le 0 \Leftrightarrow yz \le 1945(y + z - 1945)$.

Áp dụng BĐT Cauchy cho hai số dương $x$ và $y + z - 1945$, ta có

$$xyz \le 1945x(y + z - 1945) \le 1945\left(\frac{x + y + z - 1945}{2}\right)^2 = 1945\left(\frac{65}{2}\right)^2 = 2054406{,}25.$$

Đẳng thức xảy ra khi và chỉ khi $x = y = \dfrac{65}{2}$; $z = 1945$. Vậy giá trị lớn nhất của tích $xyz$ bằng $2054406{,}25$. $\square$

*Nhận xét.* Tổng quát: Với $x \ge a, y \ge b, z \ge c$, $x + y + z = k$ ($a, b \le \dfrac{k - c}{2} < c < k$) thì $\max(xyz) = \dfrac{c(k - c)^2}{4}$ khi $x = y = \dfrac{k - c}{2}$, $z = c$. Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Quảng Ngãi, Bình Định. *(PHẠM THỊ BẠCH NGỌC)*

### Bài T5/396

*Cho tam giác $ABC$ ngoại tiếp đường tròn $(I)$. Gọi $M, N, P$ lần lượt là các tiếp điểm của đường tròn $(I)$ trên các cạnh $AB, AC, BC$ và $MD, NE, PF$ là các đường cao của tam giác $MNP$. Chứng minh rằng $DA \cdot FB \cdot EC = EA \cdot DB \cdot FC$.*

**Lời giải.** *(Theo đa số các bạn).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-t5-396-hinh-1.svg' | relative_url }}" alt="Hình 1 — Chứng minh FP là phân giác góc BFC">
  <figcaption>Hình 1</figcaption>
</figure>

- Trước hết, ta chứng minh $FP$ là tia phân giác của góc $\widehat{BFC}$. Kẻ $BK$ và $CH$ vuông góc với đường thẳng $MN$. Vì $AM, AN$ là tiếp tuyến của $(I)$ nên $AM = AN \Rightarrow \widehat{AMN} = \widehat{ANM} \Rightarrow \widehat{KMB} = \widehat{HNC} \Rightarrow \triangle KMB \backsim \triangle HNC \Rightarrow \dfrac{BM}{CN} = \dfrac{KM}{HN} = \dfrac{KB}{HC}$.
  Mặt khác, do $BK \parallel PF \parallel CH$ nên $\dfrac{KB}{HC} = \dfrac{KF}{HF}$. Từ đó suy ra
  $$\frac{BM}{CN} = \frac{KM}{HN} = \frac{KF}{HF} = \frac{KF - KM}{HF - HN} = \frac{FM}{FN},$$
  kết hợp với $\widehat{BMF} = \widehat{CNF}$ ta được $\triangle BMF \backsim \triangle CNF$ (c.g.c) $\Rightarrow \widehat{MFB} = \widehat{NFC} \Rightarrow \widehat{BFP} = \widehat{CFP}$, hay $FP$ là tia phân giác của góc $\widehat{BFC}$.
- Từ kết quả trên, ta có $\dfrac{FB}{FC} = \dfrac{PB}{PC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-t5-396-hinh-2.svg' | relative_url }}" alt="Hình 2 — Ba đường cao MD, NE, PF của tam giác MNP">
  <figcaption>Hình 2</figcaption>
</figure>

Hoàn toàn tương tự, ta có $\dfrac{DA}{DB} = \dfrac{MA}{MB}$ và $\dfrac{EC}{EA} = \dfrac{NC}{NA}$. Nhân ba đẳng thức trên với nhau, lưu ý rằng $AM = AN, BM = BP, CP = CN$, ta suy ra điều phải chứng minh. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Nam Định, Nghệ An, Đồng Nai, Quảng Ngãi, TP. Hồ Chí Minh. *(PHAN THỊ MINH NGUYỆT)*

### Bài T6/396

*Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$(1 + 9abc - a - b - c)\left(\frac{1}{1 - ab} + \frac{1}{1 - bc} + \frac{1}{1 - ca}\right) \le \frac{9}{2}.$$

**Lời giải.**
- Nếu $1 + 9abc - a - b - c \le 0$ thì BĐT cần chứng minh hiển nhiên đúng.
- Nếu $1 + 9abc - a - b - c > 0$ thì từ BĐT Cauchy cho ba số dương ta có $a + b + c = (a + b + c)(a^2 + b^2 + c^2) \ge 9abc$. Suy ra $0 < 1 + 9abc - a - b - c \le 1$, do đó chỉ cần chứng minh
  $$\frac{1}{1 - ab} + \frac{1}{1 - bc} + \frac{1}{1 - ca} \le \frac{9}{2} \Leftrightarrow \frac{ab}{1 - ab} + \frac{bc}{1 - bc} + \frac{ca}{1 - ca} \le \frac{3}{2}.$$
  Từ giả thiết $a^2 + b^2 + c^2 = 1$ ta có
  $$\frac{ab}{1 - ab} \le \frac{2ab}{2 - (a^2 + b^2)} \le \frac{1}{2}\cdot\frac{(a + b)^2}{(a^2 + c^2) + (b^2 + c^2)} \le \frac{1}{2}\left(\frac{a^2}{a^2 + c^2} + \frac{b^2}{b^2 + c^2}\right).$$
  Viết hai bất đẳng thức tương tự cho $\dfrac{bc}{1 - bc}$ và $\dfrac{ca}{1 - ca}$ rồi cộng theo vế ta được điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c = \dfrac{\sqrt{3}}{3}$. $\square$

*Nhận xét.* Do đề gốc có sai sót dấu nếu $1 + 9abc - a - b - c < 0$, đề bài ở trên đã được điều chỉnh lại (hoặc có thể viết dạng $\sum \dfrac{1}{1 - ab} \le \dfrac{9}{2 + 9abc - a - b - c}$). Tuyên dương các bạn phát hiện và giải tốt từ Vĩnh Phúc, Hà Nội, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Phú Yên. *(NGUYỄN THANH HỒNG)*

### Bài T7/396

*Cho $\alpha \in \left(0; \dfrac{\pi}{2}\right)$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = (\cos\alpha + 1)\left(1 + \frac{1}{\sin\alpha}\right) + (\sin\alpha + 1)\left(1 + \frac{1}{\cos\alpha}\right).$$

**Lời giải.** Biến đổi biểu thức:

$$P = \cos\alpha + \sin\alpha + \frac{\cos\alpha + \sin\alpha + 1}{\cos\alpha\sin\alpha} + 2 \qquad (1)$$

Đặt $t = \cos\alpha + \sin\alpha = \sqrt{2}\cos\left(\alpha - \dfrac{\pi}{4}\right)$. Vì $\alpha \in \left(0; \dfrac{\pi}{2}\right)$ nên $1 < t \le \sqrt{2}$. Lại có $\cos\alpha\sin\alpha = \dfrac{t^2 - 1}{2}$. Thay vào $(1)$ ta được $P = t + \dfrac{2}{t - 1} + 2$.

Xét $f(t) = t + \dfrac{2}{t - 1} + 2$ trên $(1; \sqrt{2}]$ có $f'(t) = 1 - \dfrac{2}{(t - 1)^2} < 0$. Do đó $f(t)$ nghịch biến trên $(1; \sqrt{2}]$, suy ra $\min P = f(\sqrt{2}) = 4 + 3\sqrt{2}$, đạt được khi $\alpha = \dfrac{\pi}{4}$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Phú Thọ, Thanh Hóa, Quảng Ngãi, Hà Tĩnh, Quảng Trị, Bình Định, Khánh Hòa. *(NGUYỄN ANH DŨNG)*

### Bài T8/396

*Cho hình chóp $S.ABC$ có $SA = a, SB = b, SC = c$ và $\widehat{ASB} = \widehat{BSC} = \widehat{CSA} = \alpha$. Tính thể tích của hình chóp $S.ABC$ theo $a, b, c$ và $\alpha$.*

**Lời giải.** Ta giải bài toán tổng quát với $\widehat{ASB} = \alpha, \widehat{BSC} = \beta, \widehat{ASC} = \gamma$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-t8-396.svg' | relative_url }}" alt="Hình vẽ Bài T8/396 — Hình chóp S.ABC">
  <figcaption>Hình vẽ Bài T8/396</figcaption>
</figure>

Kẻ $AH \perp \text{mp}(BSC)$, khi đó $V_{S.ABC} = \dfrac{1}{3}S_{BSC}\cdot AH = \dfrac{1}{6}bc\sin\beta \cdot AH$ $(1)$. Kẻ $AM \perp SB$, suy ra $HM \perp SB$; gọi $N = MH \cap SC$. Áp dụng định lí côsin trong $\triangle AMN$ và $\triangle ASN$ với $AM = SM\tan\alpha$, $MN = SM\tan\beta$, $SA = \dfrac{SM}{\cos\alpha}$, $SN = \dfrac{SM}{\cos\beta}$ ta thu được:

$$\cos\widehat{AMN} = \frac{\cos\gamma - \cos\alpha\cos\beta}{\sin\alpha\sin\beta}, \qquad \sin\widehat{AMN} = \frac{\sqrt{1 + 2\cos\alpha\cos\beta\cos\gamma - (\cos^2\alpha + \cos^2\beta + \cos^2\gamma)}}{\sin\alpha\sin\beta}.$$

Vì $AH = AM\sin\widehat{AMN} = \dfrac{a\sin\alpha\sin\widehat{AMN}}{1}$ *(với $AM = a\sin\alpha$)* nên suy ra công thức tổng quát:

$$V_{S.ABC} = \frac{abc}{6}\sqrt{1 + 2\cos\alpha\cos\beta\cos\gamma - (\cos^2\alpha + \cos^2\beta + \cos^2\gamma)}.$$

Trở lại bài T8/396 với $\alpha = \beta = \gamma$, ta có

$$V_{S.ABC} = \frac{abc}{6}\sqrt{1 + 2\cos^3\alpha - 3\cos^2\alpha} = \frac{abc}{6}(1 - \cos\alpha)\sqrt{1 + 2\cos\alpha}. \quad \square$$

*Nhận xét.* Tuyên dương các bạn có lời giải gọn từ Vĩnh Phúc, Bắc Ninh, Hải Dương, Thái Bình, Nghệ An, Quảng Trị, Quảng Nam, Quảng Ngãi, Bình Định, Đồng Tháp, Đồng Nai, Bến Tre. *(HỒ QUANG VINH)*

### Bài T9/396

*Cho số nguyên dương $n$. Kí hiệu $p(n)$ là tích các chữ số khác $0$ của số đó (nếu $n$ có một chữ số thì $p(n) = n$). Xét biểu thức $S = p(1) + p(2) + \dots + p(999)$. Hỏi ước số nguyên tố lớn nhất của $S$ là bao nhiêu?*

**Lời giải.** *(Theo bạn Nguyễn Ngọc Thiện, 10A1, THPT Thanh Miện I, Hải Dương).*

Với mọi $n \in \mathbb{N}^*$ ta có $p(10n) = p(n)$; $p(10n + k) = kp(n)$ ($k = 1, 2, \dots, 9$). Suy ra

$$\sum_{k=0}^{9} p(10n + k) = p(n) + \sum_{k=1}^{9} kp(n) = 46p(n).$$

Ta có

$$S = \sum_{i=1}^{9} p(i) + \sum_{i=1}^{99}\sum_{j=0}^{9} p(10i + j) = 45 + 46\sum_{i=1}^{99} p(i) = 45 + 46\left(45 + 46\cdot 45\right) = 45(1 + 46 + 46^2) = 3^3 \cdot 5 \cdot 7 \cdot 103.$$

Vậy ước số nguyên tố lớn nhất của $S$ là $103$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Nam Định, Hưng Yên, Thái Bình, Nghệ An, Hà Tĩnh. *(ĐẶNG HÙNG THẮNG)*

### Bài T10/396

*Dãy số $(u_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi $\begin{cases} u_0 = 0 \\ u_{n+1} = \dfrac{u_n + 2008}{-u_n + 2010}, \; (n = 0, 1, 2, \dots). \end{cases}$*
a) *Chứng minh rằng dãy $(u_n)$ có giới hạn hữu hạn và tính $\lim u_n$.*
b) *Đặt $T_n = \displaystyle\sum_{k=0}^{n}\frac{1}{u_k - 2008}$. Tính $\lim\dfrac{T_n}{n + 2009}$.*

**Lời giải.** *(Theo đa số các bạn).*

a) Quy nạp chứng minh $u_n < 1$ với mọi $n \in \mathbb{N}$ vì $u_{k+1} - 1 = \dfrac{2(u_k - 1)}{-u_k + 2010} < 0$. Lại có $u_{n+1} - u_n = \dfrac{(u_n - 1)(u_n - 2008)}{-u_n + 2010} > 0$, nên dãy $(u_n)$ tăng và bị chặn trên, do đó hội tụ về $L \le 1$. Giải $L = \dfrac{L + 2008}{-L + 2010} \Leftrightarrow L^2 - 2009L + 2008 = 0$ được $L = 1$. Vậy $\lim u_n = 1$.

b) Ta có $u_k - 2008 = \dfrac{2009(u_{k-1} - 2008)}{-u_{k-1} + 2010}$, suy ra $\dfrac{1}{u_k - 2008} = \dfrac{2}{2009(u_{k-1} - 2008)} - \dfrac{1}{2009}$ ($k \in \mathbb{N}^*$). Lấy tổng từ $k = 1$ đến $n$:

$$T_n - \frac{1}{u_0 - 2008} = \frac{2}{2009}\left(T_n - \frac{1}{u_n - 2008}\right) - \frac{n}{2009} \Leftrightarrow T_n = \frac{-2}{2007(u_n - 2008)} - \frac{n}{2007} + \frac{1}{2007(u_0 - 2008)}.$$

Do $\lim u_n = 1$ và $u_0 = 0$, ta thu được $\lim\dfrac{T_n}{n + 2009} = -\dfrac{1}{2007}$. $\square$

*Nhận xét.* Nhiều bạn dùng công thức tổng quát hoặc định lí Stolz. Tuyên dương các bạn có lời giải tốt từ Yên Bái, Vĩnh Phúc, Hà Nội, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Quảng Ngãi, Khánh Hòa, Bình Định, TP. Hồ Chí Minh, Phú Yên, Bến Tre, Kiên Giang, Cần Thơ. *(THANH LOAN)*

### Bài T11/396

*Giải phương trình $4\sqrt{x + 2} + \sqrt{22 - 3x} = x^2 + 8 \qquad (1)$.*

**Lời giải.** Điều kiện xác định $-2 \le x \le \dfrac{22}{3}$. Ta có

$$x^2 + 8 - 4\sqrt{x + 2} - \sqrt{22 - 3x} = (x^2 - 4) - 4(\sqrt{x + 2} - 2) - (\sqrt{22 - 3x} - 4)$$

$$= (x - 2)(x + 2) - 4\cdot\frac{x - 2}{\sqrt{x + 2} + 2} + \frac{3(x - 2)}{\sqrt{22 - 3x} + 4} = (x - 2)\cdot A(x) \qquad (2)$$

trong đó $A(x) = x + 2 - \dfrac{4}{\sqrt{x + 2} + 2} + \dfrac{3}{\sqrt{22 - 3x} + 4}$. Dễ thấy $A(x)$ đồng biến trên $\left[-2; \dfrac{22}{3}\right]$ và $A(-1) = 0$, nên $x = -1$ là nghiệm duy nhất của $A(x) = 0$.

Kết hợp với $(2)$ suy ra PT $(1)$ có hai nghiệm: $x = -1$ và $x = 2$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Hà Nội, Nam Định, Nghệ An, Phú Yên. *(NGUYỄN MINH ĐỨC)*

### Bài T12/396

*Cho tam giác nhọn $ABC$, trực tâm $H$. Gọi $R, r$ là bán kính đường tròn ngoại tiếp và nội tiếp tam giác $ABC$. Chứng minh rằng*

$$\max\left\{\frac{HB}{HC} + \frac{HC}{HB};\; \frac{HC}{HA} + \frac{HA}{HC};\; \frac{HA}{HB} + \frac{HB}{HA}\right\} \ge \frac{2R}{r} - 2.$$

**Lời giải.** *(Theo bạn Nguyễn Chí Linh, 10A1, THPT chuyên Biên Hòa, Hà Nam).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-t12-396.svg' | relative_url }}" alt="Hình vẽ Bài T12/396 — Tam giác nhọn ABC với trực tâm H">
  <figcaption>Hình vẽ Bài T12/396</figcaption>
</figure>

Sử dụng ba bổ đề:
- *Bổ đề 1.* Với $x, y \in \left(0; \dfrac{\pi}{2}\right)$ thì $\dfrac{\tan x + \tan y}{2} \ge \tan\dfrac{x + y}{2}$.
- *Bổ đề 2.* Với mọi tam giác $ABC$, $\sum\cos A = 1 + \dfrac{r}{R}$.
- *Bổ đề 3.* Với mọi tam giác $ABC$, $\sum\cos^2 A + \sum\cos B\cos C \ge \sum\cos A$ (chứng minh qua $\prod(1 - \cos A) \ge \prod\cos A$ bằng Bổ đề 1 và đẳng thức $\sum\cos^2 A = 1 - 2\prod\cos A$).

Gọi $K$ là giao điểm của $AB$ và $CH$. Ta có $\dfrac{HA}{HB} = \dfrac{HA}{HK}\cdot\dfrac{HK}{HB} = \dfrac{\sin\widehat{HBK}}{\sin\widehat{HAK}} = \dfrac{\cos A}{\cos B}$, suy ra $\dfrac{HA}{HB} + \dfrac{HB}{HA} = \dfrac{\cos A}{\cos B} + \dfrac{\cos B}{\cos A}$.

Giả sử phản chứng cả ba biểu thức đều nhỏ hơn $\dfrac{2R}{r} - 2 = \dfrac{2}{\sum\cos A - 1} - 2$, tức là

$$(\sum\cos A - 1)(\cos B + \cos C)^2 < 2\cos B\cos C$$

và hai bất đẳng thức tương tự. Cộng ba bất đẳng thức theo vế ta được

$$(\sum\cos A - 1)\left(\sum\cos^2 A + \sum\cos B\cos C\right) < \sum\cos B\cos C.$$

Áp dụng Bổ đề 3 suy ra $(\sum\cos A - 1)\sum\cos A < \sum\cos B\cos C \Rightarrow \sum\cos^2 A + \sum\cos B\cos C < \sum\cos A$, mâu thuẫn với Bổ đề 3. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

*Nhận xét.* Ngoài bạn Linh, các bạn ở Phú Yên và Hà Nội cũng có lời giải đúng. *(NGUYỄN MINH HÀ)*

### Bài L1/396

*Một đứa trẻ ném một hòn đá dưới góc $\alpha$ so với phương ngang. Bỏ qua sức cản của không khí. Hỏi với những góc $\alpha$ có giá trị nằm trong khoảng nào thì hòn đá sẽ luôn luôn bay ra xa đứa trẻ?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-l1-396.svg' | relative_url }}" alt="Hình vẽ Bài L1/396 — Quỹ đạo ném xiên và điều kiện r vuông góc v">
  <figcaption>Hình vẽ Bài L1/396</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ như hình vẽ: $v_x = v_0\cos\alpha$, $x = v_0 t\cos\alpha$; $v_y = v_0\sin\alpha - gt$, $y = v_0 t\sin\alpha - \dfrac{gt^2}{2}$.

Khoảng cách $|\vec{r}|$ đạt cực trị khi $\vec{r} \perp \vec{v} \Leftrightarrow \dfrac{y}{x} = -\dfrac{v_x}{v_y} \Leftrightarrow \dfrac{v_0\sin\alpha - \frac{gt}{2}}{v_0\cos\alpha} = -\dfrac{v_0\cos\alpha}{v_0\sin\alpha - gt} \Leftrightarrow g^2 t^2 - 3v_0 g t\sin\alpha + 2v_0^2 = 0 \quad (1)$.

Để $|\vec{r}|$ luôn tăng thì PT $(1)$ vô nghiệm theo $t$, tức là $\Delta = 9v_0^2 g^2\sin^2\alpha - 8v_0^2 g^2 < 0 \Rightarrow \sin\alpha < \dfrac{2\sqrt{2}}{3} \Rightarrow \alpha < 70{,}5^\circ$. Vậy $0^\circ < \alpha < 70{,}5^\circ$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng từ Nghệ An, Vĩnh Phúc, Bến Tre, Thanh Hóa, Bình Phước. *(NGUYỄN XUÂN QUANG)*

### Bài L2/396

*Một vật sáng $AB$ đặt vuông góc với trục chính của một thấu kính hội tụ có tiêu cự $f$ (điểm $A$ nằm trên trục chính), cách thấu kính một khoảng $d$ (với $d > f$).*
1) *Bằng phương pháp hình học, chứng minh rằng khoảng cách $d'$ từ thấu kính đến ảnh $A_1B_1$ của $AB$ tạo bởi thấu kính được tính theo $d$ và $f$ là $d' = \dfrac{df}{d - f}$.*
2) *Từ vị trí đã cho, nếu dịch chuyển vật $AB$ lại gần thấu kính thêm một đoạn bằng $10\text{ cm}$ sao cho nó vẫn vuông góc với trục chính thì ảnh của vật qua thấu kính là ảnh thật $A_2B_2$ cách $A_1B_1$ một khoảng là $20\text{ cm}$ và cao gấp $2$ lần $A_1B_1$. Tính tiêu cự của thấu kính.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/400/figures/11-l2-396.svg' | relative_url }}" alt="Hình vẽ Bài L2/396 — Ảnh qua thấu kính hội tụ">
  <figcaption>Hình vẽ Bài L2/396</figcaption>
</figure>

**Lời giải.**
1) Hai tam giác $OAB$ và $OA_1B_1$ đồng dạng nên $\dfrac{A_1B_1}{AB} = \dfrac{OA_1}{OA} = \dfrac{d'}{d}$ $(1)$. Hai tam giác $FAB$ và $FOC$ đồng dạng nên $\dfrac{OC}{AB} = \dfrac{FO}{FA} = \dfrac{f}{d - f}$ $(2)$. Do $A_1B_1 = OC$ $(3)$, từ $(1), (2), (3)$ suy ra $\dfrac{d'}{d} = \dfrac{f}{d - f} \Rightarrow d' = \dfrac{df}{d - f}$.
2) Ảnh dịch chuyển cùng chiều với vật nên $d_2 = d_1 - 10$, $d'_2 = d'_1 + 20$. Theo bài ra $\dfrac{A_2B_2}{A_1B_1} = 2 \Rightarrow \dfrac{d'_2}{d_2} = \dfrac{2d'_1}{d_1}$, suy ra

$$\frac{d'_1 + 20}{d_1 - 10} = \frac{2d'_1}{d_1} \Rightarrow 20(d_1 + d'_1) = d_1 d'_1 \Rightarrow \frac{1}{d_1} + \frac{1}{d'_1} = \frac{1}{20} = \frac{1}{f} \Rightarrow f = 20\text{ cm}. \quad \square$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng và gọn từ Thái Nguyên, Hà Nam, Hưng Yên, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Bình Định, Cần Thơ, Quảng Ngãi, Bến Tre. *(NGUYỄN VĂN THUẬN)*

*(Cuối trang 28 còn có thông báo giới thiệu bộ sách mới «Tuyển chọn theo chuyên đề chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học, Cao đẳng môn Toán» Tập 1 & Tập 2 của Tòa soạn THTT.)*
