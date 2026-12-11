---
layout: thtt_article
title: "Hướng dẫn giải đề thi tuyển sinh vào lớp 10 THPT chuyên, TP. Hà Nội, môn Toán (chuyên Tin), năm học 2023–2024"
slug: "02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-tin-ha-noi-2023-2024"
section: "Đề thi & Lời giải"
author: "Trần Quang Thuận (GV Trung học Vinschool Ocean Park Hà Nội) giới thiệu"
issue: 562
month: 4
year: 2024
magazine_pages: "7–9"
lang: vi
permalink: /thtt/562/02-huong-dan-giai-de-thi-tuyen-sinh-lop-10-chuyen-tin-ha-noi-2023-2024/
---

**Môn:** Toán (chuyên Tin) &middot; **Thời gian làm bài:** 150 phút

### Câu I

1) *Giải phương trình*
$$2x + 2 = (5 - x)\sqrt{3x - 2} \quad (1).$$

2) *Giải hệ phương trình*
$$\begin{cases} x + y + 3xy = 9 \\ x^3 + y^3 = 9. \end{cases}$$

**Lời giải.**

1) ĐKXĐ: $x \ge \dfrac{2}{3}$. Khi đó:
$$\begin{aligned}
(1) &\Leftrightarrow 5x - 3x + 2 = 5\sqrt{3x - 2} - x\sqrt{3x - 2} \\
&\Leftrightarrow 5x - 5\sqrt{3x - 2} + x\sqrt{3x - 2} - 3x + 2 = 0 \\
&\Leftrightarrow 5\left(x - \sqrt{3x - 2}\right) + \sqrt{3x - 2}\left(x - \sqrt{3x - 2}\right) = 0 \\
&\Leftrightarrow \left(x - \sqrt{3x - 2}\right)\left(5 + \sqrt{3x - 2}\right) = 0.
\end{aligned}$$
- **TH1:** $x - \sqrt{3x - 2} = 0 \Rightarrow x^2 - 3x + 2 = 0 \Rightarrow \left[\begin{array}{l} x = 1 \\ x = 2. \end{array}\right.$
- **TH2:** $5 + \sqrt{3x - 2} = 0$ (vô nghiệm).

Đối chiếu điều kiện ta được tập nghiệm của phương trình là $S = \{1; 2\}$.

2) Đặt $S = x + y,\; P = xy$. Vì $(x + y)^2 \ge 4xy \Rightarrow S^2 \ge 4P$. Hệ phương trình trở thành:
$$\begin{cases} S + 3P = 9 & (1) \\ S^3 - 3PS = 9 & (2). \end{cases}$$
Thay $P = \dfrac{9 - S}{3}$ vào $(2)$, ta được:
$$S^3 + S^2 - 9S - 9 = 0 \Leftrightarrow \left[\begin{array}{l} S = -1 \\ S = 3 \\ S = -3. \end{array}\right.$$
- Với $S = -1 \Rightarrow P = \dfrac{10}{3}$ (loại vì $S^2 < 4P$).
- Với $S = 3 \Rightarrow P = 2 \Rightarrow \begin{cases} x + y = 3 \\ xy = 2. \end{cases}$ Từ đó tìm được $(x; y) = (1; 2)$ hoặc $(x; y) = (2; 1)$.
- Với $S = -3 \Rightarrow P = 4$ (loại vì $S^2 < 4P$).

Vậy tập nghiệm của hệ là $S = \{(1; 2); (2; 1)\}$.

### Câu II

1) *Cho $p$ là số nguyên tố lớn hơn $3$. Chứng minh số $A = 2^{p^2 + 2} - 8$ chia hết cho $21$.*

2) *Tìm tất cả các số nguyên $x$ và $y$ thỏa mãn $x^3 - y^3 = 2(x - y)^2 + 17$.*

**Lời giải.**

1) Vì $p$ là số nguyên tố lớn hơn $3$ nên $p$ không chia hết cho $3$ và $p$ là số nguyên lẻ. Suy ra $p^2$ chia $3$ dư $1$, nên $p^2 + 2$ chia hết cho $3$. Do đó $p^2 + 2 = 3n$ với $n \in \mathbb{N}$.
Ta có: $A = 2^{3n} - 8 = (8^n - 1) - 7$. Suy ra $A \;\vdots\; 7$.
Do $p^2 + 2$ là số nguyên lẻ nên $p^2 + 2 = 2k + 1$ với $k \in \mathbb{N}$. Ta có: $A = 2^{2k+1} - 8 = 2(4^k - 1) - 6$. Suy ra $A \;\vdots\; 3$.
Vì $\text{ƯCLN}(3; 7) = 1$ và $3 \cdot 7 = 21$ nên $A \;\vdots\; 21$.

2) Ta có: $(x - y)(x^2 + xy + y^2) = 2(x - y)^2 + 17$.
Mà $2(x - y)^2 + 17 > 0$ với mọi $x, y$ suy ra $x - y > 0$. Dễ thấy rằng $x - y$ là ước của $17$.
- **TH1:** $x - y = 1 \Rightarrow x^3 - y^3 = 19$. Tìm được $(x; y) = (3; 2)$ hoặc $(x; y) = (-2; -3)$.
- **TH2:** $x - y = 17 \Rightarrow x^3 - y^3 = 595 \Rightarrow xy = -\dfrac{254}{3}$ (loại).

Vậy $(x; y) = (3; 2)$ hoặc $(x; y) = (-2; -3)$.

### Câu III

1) *Cho đa thức $f(x) = x^4 + 2x^3 + 3x^2 + 2022x + 2023$. Chứng minh đa thức $f(x)$ không có nghiệm hữu tỉ.*

2) *Với các số thực $a, b$ và $c$ thỏa mãn $(a + 1)(b + 1)(c + 1) = (a - 1)(b - 1)(c - 1)$, tìm giá trị nhỏ nhất của biểu thức $A = |a| + |b| + |c|$.*

**Lời giải.**

1) Đa thức $f(x)$ là đa thức có các hệ số nguyên có hệ số cao nhất là $1$. Do đó nếu đa thức $f(x)$ có nghiệm hữu tỉ, nghiệm đó là nghiệm nguyên. Giả sử $x = a$ là một nghiệm hữu tỉ của đa thức $f(x)$. Khi đó $a \in \mathbb{Z},\; a \neq 0$ và $f(a) = 0$. Suy ra $a$ là ước của $2023$. Từ đó $a$ là số nguyên lẻ. Suy ra $a^4,\; 3a^2$ là các số nguyên lẻ. Do đó $f(a) = a^4 + 2a^3 + 3a^2 + 2022a + 2023$ là số nguyên lẻ. Điều này mâu thuẫn với $f(a) = 0$. Suy ra điều giả sử là sai. Do đó đa thức $f(x)$ không có nghiệm hữu tỉ.

2) Ta có $(a + 1)(b + 1)(c + 1) = (a - 1)(b - 1)(c - 1)$, suy ra $ab + bc + ca = -1$. Ta có:
$$A^2 = a^2 + b^2 + c^2 + 2|ab| + 2|bc| + 2|ca| = (a + b + c)^2 + 2(|ab| + |bc| + |ca|) + 2;$$
$$|ab| + |bc| + |ca| \ge |ab + bc + ca| \Rightarrow |ab| + |bc| + |ca| \ge 1 \Rightarrow A^2 \ge 4 \xrightarrow{\text{do } A \ge 0} A \ge 2.$$
Dấu "$=$" xảy ra khi $a = 1,\; b = -1,\; c = 0 \Rightarrow \min A = 2$.

### Câu IV

*Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại hai điểm phân biệt $A$ và $B$ ($R < R' < OO'$). Gọi $PQ$ là tiếp tuyến chung của hai đường tròn $(O)$ và $(O')$ với $P \in (O)$ và $Q \in (O')$. Đường thẳng $PQ$ cắt đường thẳng $OO'$ tại điểm $S$. Qua điểm $S$ vẽ một đường thẳng cắt đường tròn $(O)$ tại hai điểm $E, F$ và cắt đường tròn $(O')$ tại hai điểm $G, H$ sao cho $SE < SF < SG < SH$.*

1) *Chứng minh đường thẳng $OE$ song song với đường thẳng $O'G$.*
2) *Chứng minh $SA^2 = SP \cdot SQ$.*
3) *Tiếp tuyến tại điểm $A$ của đường tròn $(O)$ cắt đường thẳng $OO'$ tại điểm $M$. Tiếp tuyến tại điểm $A$ của đường tròn $(O')$ cắt đường thẳng $OO'$ tại điểm $N$. Đường thẳng $ME$ cắt đoạn thẳng $AB$ tại điểm $I$. Chứng minh $\dfrac{EA^2}{EB^2} = \dfrac{IA}{IB}$ và ba điểm $N, I, H$ là ba điểm thẳng hàng.*

**Lời giải.**

1) Gọi $K$ và $K'$ lần lượt là hình chiếu của $O$ và $O'$ trên đường thẳng $SE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-cau4-1.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 1 đề thi chuyên Tin Hà Nội 2023-2024">
  <figcaption>Hình vẽ Câu IV.1</figcaption>
</figure>

Khi đó:
$$\frac{OK}{O'K'} = \frac{SO}{SO'} = \frac{OP}{O'Q} = \frac{R}{R'} = \frac{OE}{O'G}.$$
Suy ra $\triangle OEK \backsim \triangle O'GK'$ (c.g.c) $\Rightarrow \widehat{OEK} = \widehat{O'GK'} \Rightarrow OE \parallel O'G$.

2) Đường thẳng $SA$ cắt lại $(O)$ tại $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-cau4-2.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 2 đề thi chuyên Tin Hà Nội 2023-2024">
  <figcaption>Hình vẽ Câu IV.2</figcaption>
</figure>

Chứng minh tương tự câu 1, ta có $OC \parallel O'A$. Suy ra:
$$\frac{SC}{SA} = \frac{R}{R'} \Rightarrow \frac{SC}{SA} = \frac{SP}{SQ} \Rightarrow CP \parallel AQ$$
$$\Rightarrow \widehat{SQA} = \widehat{SPC} = \widehat{SAP} \Rightarrow \triangle SPA \backsim \triangle SAQ \Rightarrow SA^2 = SP \cdot SQ.$$

3) Gọi $X$ là giao điểm của $ME$ và $(O)$ ($X \neq E$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-02-cau4-3.svg' | relative_url }}" alt="Hình vẽ Câu IV ý 3 đề thi chuyên Tin Hà Nội 2023-2024">
  <figcaption>Hình vẽ Câu IV.3</figcaption>
</figure>

Khi đó: $\triangle MAE \backsim \triangle MXA$ (g.g). Suy ra $\dfrac{AE}{XA} = \dfrac{MA}{MX}$.

Lại có $\triangle IAE \backsim \triangle IXB$ (g.g), suy ra $\dfrac{AE}{XB} = \dfrac{IA}{IX}$. Từ đó:
$$\frac{AE^2}{XA \cdot XB} = \frac{IA \cdot MA}{IX \cdot MX}.$$
Chứng minh tương tự, ta được $\dfrac{BE^2}{XA \cdot XB} = \dfrac{IB \cdot MB}{IX \cdot MX}$.
Vì $MA = MB$ nên $\dfrac{EA^2}{EB^2} = \dfrac{IA}{IB}$.

Gọi $D$ là giao điểm của đường thẳng $SA$ và $(O')$ ($D \neq A$). Ta chứng minh được:
$$\frac{AE}{GD} = \frac{R}{R'} \Rightarrow \triangle SGD \backsim \triangle SAH \text{ (g.g)} \Rightarrow \frac{GD}{AH} = \frac{SG}{SA} \Rightarrow \frac{AE}{AH} = \frac{R}{R'} \cdot \frac{SG}{SA}.$$
Tương tự: $\dfrac{BE}{BH} = \dfrac{R}{R'} \cdot \dfrac{SG}{SB}$.
Vì $SA = SB$ nên $\dfrac{AE}{AH} = \dfrac{EB}{HB} \Rightarrow \dfrac{EA}{EB} = \dfrac{HA}{HB}$.

Giả sử $NH$ cắt $AB$ tại $I'$. Chứng minh tương tự như ở trên, ta được $\dfrac{HA^2}{HB^2} = \dfrac{I'A}{I'B}$.
Mà $\dfrac{EA}{EB} = \dfrac{HA}{HB}$ nên $\dfrac{EA^2}{EB^2} = \dfrac{I'A}{I'B}$. Suy ra $\dfrac{IA}{IB} = \dfrac{I'A}{I'B}$. Do đó $I \equiv I'$. Suy ra $N, I, H$ thẳng hàng.

### Câu V

*Trên bàn có hai túi kẹo: túi thứ nhất có $18$ viên kẹo, túi thứ hai có $21$ viên kẹo. An và Bình cùng chơi một trò chơi như sau: mỗi lượt chơi, một bạn sẽ lấy đi $1$ viên kẹo từ một túi bất kỳ hoặc là mỗi túi lấy đi $1$ viên kẹo. Hai bạn luân phiên thực hiện lượt chơi của mình. Người đầu tiên không thể thực hiện được lượt chơi của mình là người thua cuộc, người còn lại là người thắng cuộc. Nếu An là người lấy kẹo trước, hãy chỉ ra chiến thuật chơi của An để An là người thắng cuộc.*

**Lời giải.** Ta định nghĩa *lượt chơi chiến thắng* là lượt chơi mà sau khi chơi, số viên kẹo còn lại trong mỗi túi đều là số chẵn. Chiến thuật chơi như sau:

- Lượt chơi đầu tiên, An lấy $1$ viên ở túi kẹo thứ hai. Kết thúc lượt chơi này, số viên kẹo ở túi thứ nhất và túi thứ hai lần lượt là $18$ viên và $20$ viên. Như vậy An đã thực hiện lượt chơi chiến thắng.
- Đến lượt chơi của Bình, Bình có thể lựa chọn $1$ trong $3$ cách chơi:
  - *Cách 1:* Bình chỉ chọn $1$ viên ở túi kẹo thứ nhất, thì sau lượt chơi túi kẹo thứ nhất còn $17$ viên, túi kẹo thứ hai còn $20$ viên.
  - *Cách 2:* Bình chỉ chọn $1$ viên ở túi kẹo thứ hai, thì sau lượt chơi túi kẹo thứ nhất còn $18$ viên, túi kẹo thứ hai còn $19$ viên.
  - *Cách 3:* Bình chọn $1$ viên kẹo ở mỗi túi, thì sau lượt chơi túi kẹo thứ nhất còn $17$ viên, túi kẹo thứ hai còn $19$ viên.

Sau lượt chơi của Bình, có ít nhất một túi kẹo trên bàn có số viên kẹo còn lại là số lẻ. Như vậy Bình không thực hiện được lượt chơi chiến thắng.

- Tiếp đó, đến lượt chơi của An, An thực hiện được lượt chơi chiến thắng như sau:
  - Nếu số kẹo ở cả hai túi là số lẻ, An lấy mỗi túi một viên.
  - Nếu số kẹo ở một trong hai túi là số lẻ, túi còn lại có số kẹo là số chẵn thì An lấy $1$ viên kẹo ở túi kẹo có số kẹo là số lẻ.

Như vậy An đã thực hiện được lượt chơi chiến thắng. Cứ tiếp tục chơi như vậy, An luôn thực hiện được lượt chơi chiến thắng.

Vì số kẹo là hữu hạn nên sau một số lượt chơi thì An thực hiện lượt chơi chiến thắng để đưa số kẹo trong cả hai túi về bằng $0$. Khi đó, đến lượt Bình lấy kẹo thì Bình không thể lấy được viên kẹo nào nên An là người thắng cuộc.
