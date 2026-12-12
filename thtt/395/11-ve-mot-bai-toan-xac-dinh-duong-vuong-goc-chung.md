---
layout: thtt_article
title: "Về một bài toán xác định đường vuông góc chung của hai đường chéo nhau"
slug: "11-ve-mot-bai-toan-xac-dinh-duong-vuong-goc-chung"
section: "Nhiều cách giải cho một bài toán"
author: "Phạm Bảo (Hà Nội)"
issue: 395
month: "05"
year: 2010
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/395/11-ve-mot-bai-toan-xac-dinh-duong-vuong-goc-chung/
---

Trong chương trình ôn thi tuyển sinh vào các trường Đại học, bài toán "xác định và tính độ dài đường vuông góc chung của hai đường thẳng chéo nhau" thường là khó. Sau đây là bốn cách giải của cùng một bài toán về vấn đề này. Hi vọng bài viết sẽ giúp ích cho các em học sinh trong việc tìm lời giải các bài tương tự.

**BÀI TOÁN.** *Cho hình lập phương $ABCD.EFGH$ cạnh $a$. Hãy xác định và tính độ dài đường vuông góc chung của $AH$ và $DB$.*

### Phương pháp tổng hợp

#### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/11-hinh-1.svg' | relative_url }}" alt="Hình 1 — Xác định đường vuông góc chung MN của AH và DB theo Cách 1">
  <figcaption>Hình 1</figcaption>
</figure>

Trên hình 1: $M$ trên $AH$; $N$ trên $DB$; $MN$ là đường vuông góc chung của $AH$ và $DB$. Từ $M$ kẻ $MP \perp AD$ thì $MP \perp (ABCD)$ và $PN \perp DB$ (theo định lí ba đường vuông góc). Tương tự, kẻ $NQ \perp AD$ thì $NQ \perp (ADHE)$ và $QM \perp AH$. Hai tam giác $AMQ$ và $DNP$ vuông cân nên
$$DQ = QN = QP = PM = PA = \frac{a}{3}.$$
Lại có
$$PN = \frac{a\sqrt{2}}{3};\quad MN^2 = MP^2 + PN^2 = \left(\frac{a}{3}\right)^2 + \left(\frac{a\sqrt{2}}{3}\right)^2 \Rightarrow MN = \frac{a\sqrt{3}}{3}.$$

Cách xác định vị trí các điểm $M$ và $N$ suy ra từ hai điểm $P$ và $Q$ chia đoạn $DA$ thành ba phần bằng nhau. $\blacksquare$

#### Cách 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/11-hinh-2.svg' | relative_url }}" alt="Hình 2 — Xác định đường vuông góc chung MN qua mặt phẳng (AHF)">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $HF \parallel DB$ và tam giác $AHF$ đều. Mặt phẳng $(AHF)$ qua $AH$ và song song với $DB$. Gọi $I, O, P$ theo thứ tự là tâm của các hình vuông $EFGH$, $ABCD$, $AEHD$. $CE$ cắt mp$(AHF)$ tại $K$ là giao của $AI$ và $CE$. Dễ thấy $K$ là trọng tâm của tam giác $AHF$. $FI \perp EG$ nên $FI \perp (EGCA)$ do đó $FI \perp CK$. Tương tự $HP \perp (CDE)$ nên $HP \perp CK$. Suy ra $CK \perp (AHF)$. Từ $O$ kẻ $OJ \parallel CK$. Từ $J$ kẻ $JM \parallel HI$. Từ $M$ kẻ $MN \parallel JO$. Tứ giác $OJMN$ là hình chữ nhật và $MN$ là đường vuông góc chung của $AH$ và $DB$. Ta có
$$MN = OJ = \frac{1}{2}CK = \frac{1}{3}CE = \frac{a\sqrt{3}}{3}.$$
Còn $NO = MJ = \dfrac{1}{3}HI = \dfrac{1}{6}BD$ và $DN = \dfrac{1}{3}DB$; $\dfrac{AM}{AH} = \dfrac{AJ}{AI} = \dfrac{1}{3} \Rightarrow AM = \dfrac{1}{3}AH$. Từ đó suy ra cách xác định vị trí các điểm $M, N$. $\blacksquare$

### Phương pháp vectơ

#### Cách 3 *(xem h. 2 hoặc bạn đọc tự vẽ hình)*

Lấy $A$ làm gốc và ba vectơ cơ sở là $\overrightarrow{AD} = \vec{a}$, $\overrightarrow{AB} = \vec{b}$, $\overrightarrow{AE} = \vec{c}$, $|\vec{a}| = |\vec{b}| = |\vec{c}| = a$ và
$$\overrightarrow{AH} = \vec{a} + \vec{c};\quad \overrightarrow{AM} = k\cdot\overrightarrow{AH} = k(\vec{a} + \vec{c}),$$
$$\overrightarrow{DB} = \vec{b} - \vec{a},\quad \overrightarrow{DN} = m\overrightarrow{DB} = m(\vec{b} - \vec{a}),$$
$$\overrightarrow{MN} = \overrightarrow{AN} - \overrightarrow{AM} = \overrightarrow{AD} + \overrightarrow{DN} - \overrightarrow{AM} = \vec{a} + m(\vec{b} - \vec{a}) - k(\vec{a} + \vec{c}) = (1 - m - k)\vec{a} + m\vec{b} - k\vec{c}.$$

Vì $\overrightarrow{MN}\cdot\overrightarrow{DB} = 0$ nên
$$\left((1 - m - k)\vec{a} + m\vec{b} - k\vec{c}\right)(\vec{b} - \vec{a}) = ma^2 + (k + m - 1)a^2 = 0 \Rightarrow 2m + k - 1 = 0 \quad (1)$$

Vì $\overrightarrow{MN}\cdot\overrightarrow{AH} = 0$ nên
$$\left((1 - m - k)\vec{a} + m\vec{b} - k\vec{c}\right)(\vec{a} + \vec{c}) = (1 - m - k)a^2 - ka^2 = 0 \Rightarrow 1 - m - 2k = 0 \quad (2)$$

Từ $(1)$ và $(2)$ ta thu được $m = k = \dfrac{1}{3}$, do đó
$$\overrightarrow{MN} = \frac{1}{3}\vec{a} + \frac{1}{3}\vec{b} - \frac{1}{3}\vec{c},\quad MN^2 = \frac{a^2}{3},\quad MN = \frac{a\sqrt{3}}{3}.$$
Từ $\overrightarrow{AM} = \dfrac{1}{3}\overrightarrow{AH}$; $\overrightarrow{DN} = \dfrac{1}{3}\overrightarrow{DB}$ ta có cách xác định vị trí các điểm $M, N$. $\blacksquare$

### Phương pháp tọa độ

#### Cách 4 *(h. 3)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/11-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hệ trục tọa độ Axyz gắn vào hình lập phương">
  <figcaption>Hình 3</figcaption>
</figure>

Lấy góc tam diện vuông đỉnh $A$ của hình lập phương làm hệ trục chuẩn $Axyz$. Các đỉnh $D, B, E$ lần lượt nằm trên $Ax, Ay, Az$. Để tiện tính toán lấy cạnh hình lập phương $a = 1$. Tọa độ các đỉnh $A(0; 0; 0)$, $D(1; 0; 0)$, $B(0; 1; 0)$, $E(0; 0; 1)$, $C(1; 1; 0)$, $G(1; 1; 1)$, $F(0; 1; 1)$, $H(1; 0; 1)$.

Vì $\overrightarrow{AH} = (1; 0; 1)$ nên PT dạng tham số của $AH$ là $\begin{cases} x = t_1 \\ y = 0 \\ z = t_1 \end{cases}$ ($t_1 \in \mathbb{R}$).

Lại có $\overrightarrow{DB} = (-1; 1; 0)$ nên PT dạng tham số của đường thẳng $BD$ là $\begin{cases} x = -t_2 + 1 \\ y = t_2 \\ z = 0 \end{cases}$ ($t_2 \in \mathbb{R}$).

Do $MN \perp DB$ và $MN \perp AH$ nên vectơ chỉ phương của $\overrightarrow{MN}$ là
$$\vec{u}_{MN} = [\vec{u}_{AH}, \vec{u}_{DB}] = \left(\begin{vmatrix} 0 & 1 \\ 1 & 0 \end{vmatrix}; \begin{vmatrix} 1 & 1 \\ 0 & -1 \end{vmatrix}; \begin{vmatrix} 1 & 0 \\ -1 & 1 \end{vmatrix}\right) = (-1; -1; 1).$$

$M \in AH$, tọa độ của $M(t_1; 0; t_1)$, $N \in DB$, tọa độ của $N(-t_2 + 1; t_2; 0)$; $\overrightarrow{MN} = (-t_2 + 1 - t_1; t_2; -t_1)$, $\overrightarrow{MN} = k\vec{u}_{MN} = (-k; -k; k)$ ta có hệ PT
$$\begin{cases} -t_2 - t_1 + 1 = -k \\ t_2 = -k \\ -t_1 = k \end{cases} \Rightarrow \begin{cases} k = -\dfrac{1}{3} \\[6pt] t_1 = \dfrac{1}{3} \\[6pt] t_2 = \dfrac{1}{3}. \end{cases}$$
*(Lưu ý: Bản in gốc trang 29 ghi $k = \frac{1}{3}$, thực tế với $\vec{u}_{MN}=(-1;-1;1)$ thì $k = -\frac{1}{3}$ và vẫn cho $t_1 = t_2 = \frac{1}{3}$.)*

Do đó $M\left(\dfrac{1}{3}; 0; \dfrac{1}{3}\right)$, $N\left(\dfrac{2}{3}; \dfrac{1}{3}; 0\right)$, $\overrightarrow{MN} = \left(\dfrac{1}{3}; \dfrac{1}{3}; -\dfrac{1}{3}\right)$; $MN = \dfrac{\sqrt{3}}{3}$ (khi $a = 1$, bản in gốc ghi nhầm mẫu $2$). Với $a$ tùy ý thì $MN = \dfrac{a\sqrt{3}}{3}$. $\blacksquare$

### Nhận xét

Trong bốn cách giải trên: *Cách 1* đơn giản nhất vì đã tận dụng được tính chất của hai mặt phẳng vuông góc và định lí về ba đường thẳng vuông góc. *Cách 2* sử dụng quy tắc: Muốn xác định được đường vuông góc chung của hai đường thẳng chéo nhau phải xác định được mặt phẳng qua đường này và song song với đường kia. Từ đó tìm đường thẳng vuông góc với mặt phẳng và suy ra cách xác định đường vuông góc chung. *Cách 3* chọn hệ vectơ cơ sở gồm gốc và ba vectơ không đồng phẳng, chỉ rõ tính chất cơ bản của hệ đó. Trong bài này ta chọn gốc là $A$ và ba vectơ cơ sở là $\overrightarrow{AD} = \vec{a}, \overrightarrow{AB} = \vec{b}, \overrightarrow{AE} = \vec{c}$ với tính chất $|\vec{a}| = |\vec{b}| = |\vec{c}| = a$, $\vec{a}\vec{b} = \vec{b}\vec{c} = \vec{c}\vec{a} = 0$. *Cách 4* cũng tương tự như cách 3, ngoài việc chọn hệ tọa độ nên "Số hóa" các dữ kiện để việc tính toán được dễ dàng.

### Bài tập tự luyện

1. Cho hai hình chữ nhật $ABCD$ và $ABEF$ không cùng trong một mặt phẳng. Góc nhị diện tạo bởi hai mặt phẳng $(ABCD)$ và $(ABEF)$ bằng $60^\circ$, cạnh $AB = a$, $AD = AF = a\sqrt{2}$.
   - a) Chứng minh đường thẳng $AC$ vuông góc với đường thẳng $BF$.
   - b) Xác định và tính độ dài đường vuông góc chung của $AC$ và $BF$.

2. Cho hình chóp $S.ABC$. Đáy $ABC$ là tam giác vuông tại $B$. Góc $\widehat{ACB} = 60^\circ$, cạnh $AC = 2a$, cạnh $SA$ vuông góc với đáy. Cạnh $SB$ tạo với đáy một góc $60^\circ$. Xác định và tính độ dài đường vuông góc chung của $AB$ và $SC$; $AC$ và $SB$.
