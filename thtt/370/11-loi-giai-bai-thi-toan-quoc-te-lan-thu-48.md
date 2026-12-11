---
layout: thtt_article
title: "Lời giải bài thi Toán Quốc tế lần thứ 48"
slug: "11-loi-giai-bai-thi-toan-quoc-te-lan-thu-48"
section: "Olympic Quốc tế"
author: "Vũ Đình Hòa (Trưởng đoàn Việt Nam thi Toán Quốc tế lần thứ 48)"
issue: 370
month: "04"
year: 2008
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/370/11-loi-giai-bai-thi-toan-quoc-te-lan-thu-48/
---

### Bài 1

*Cho trước các số thực $a_1, a_2, \ldots, a_n$. Với mỗi $i$ ($1 \le i \le n$) đặt $d_i = \max\{a_j : 1 \le j \le i\} - \min\{a_j : i \le j \le n\}$ và đặt $d = \max\{d_i : 1 \le i \le n\}$.*

a) *Chứng minh rằng, với các số thực $x_1 \le x_2 \le \cdots \le x_n$ tùy ý, ta có*

$$\max\{|x_i - a_i| : 1 \le i \le n\} \ge \frac{d}{2} \qquad (*)$$

b) *Hãy chỉ ra rằng tồn tại các số thực $x_1 \le x_2 \le \cdots \le x_n$ sao cho bất đẳng thức $(*)$ trở thành đẳng thức.*

**Lời giải.** Với mỗi $i$ ($1 \le i \le n$) ta kí hiệu $M_i = \max\{a_j : 1 \le j \le i\}$ và $m_i = \min\{a_j : i \le j \le n\}$.

a) Giả sử $d = d_q$ với $1 \le q \le n$ và giả sử $d_q = a_p - a_r$ với $1 \le p \le q \le r \le n$. Khi đó với mọi dãy $x_1 \le x_2 \le \cdots \le x_n$ ta có:

$$|x_p - a_p| + |x_r - a_r| \ge (a_p - x_p) + (x_r - a_r) = (x_r - x_p) + (a_p - a_r) \ge a_p - a_r = d,$$

suy ra $|x_p - a_p| \ge \dfrac{d}{2}$ hoặc $|x_r - a_r| \ge \dfrac{d}{2}$. Vậy $\max\{|x_i - a_i| : 1 \le i \le n\} \ge \dfrac{d}{2}$.

b) Xét dãy $(x_i)$ với $x_i := \dfrac{M_i + m_i}{2}$. Vì $M_i \le M_{i+1}$ và $m_i \le m_{i+1}$ nên $(x_i)$ là dãy không giảm. Do $m_i \le a_i \le M_i$ nên:

$$-\frac{d}{2} \le -\frac{d_i}{2} \le -\frac{M_i - m_i}{2} = x_i - M_i \le x_i - a_i \le x_i - m_i = \frac{M_i - m_i}{2} = \frac{d_i}{2} \le \frac{d}{2},$$

do đó $\max\{|x_i - a_i| : 1 \le i \le n\} \le \dfrac{d}{2}$. Kết hợp với a), ta có đẳng thức $\max\{|x_i - a_i| : 1 \le i \le n\} = \dfrac{d}{2}$ phải xảy ra (đpcm). $\square$

### Bài 2

*Xét năm điểm $A, B, C, D$ và $E$ sao cho $ABCD$ là một hình bình hành và $BCED$ là một tứ giác nội tiếp. Cho $\lambda$ là một đường thẳng đi qua $A$ cắt đoạn thẳng $DC$ tại $F$ và cắt đường thẳng $BC$ tại $G$. Giả sử rằng $EF = EG = EC$. Chứng minh rằng $\lambda$ là phân giác của góc $DAB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/imo48-bai2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài 2 IMO 48">
</figure>

**Lời giải.** Ta cần chứng minh $CF = CG$ thì $\lambda$ là phân giác của góc $BAD$. Thật vậy, giả sử $CF > CG$ (trường hợp $CF < CG$ chứng minh tương tự). Do $EF = EG = EC$ nên $E$ là tâm đường tròn ngoại tiếp tam giác $CFG$.

Từ $CF > CG$ ta có $EK < EL$, ở đó $K$ và $L$ theo thứ tự là trung điểm $CF$ và $CG$. Do tứ giác $BCED$ nội tiếp nên $\widehat{LBE} = \widehat{KDE}$, suy ra hai tam giác vuông $LBE$ và $KDE$ đồng dạng với nhau, do đó $DK < BL$. Do $FK > CL$ và $DK < BL$ (từ đề gốc xét tương ứng $DK - FK < BL - CL$, hay $DF < BC$). Vì $AD = BC$, nên trong tam giác $ADF$ có $AD > DF$, điều này vô lí vì tam giác $ADF$ đồng dạng với tam giác $GCF$ với cạnh $CF > CG$ (đpcm). $\square$

### Bài 3

*Trong một kì thi học sinh giỏi toán có một số thí sinh là bạn bè của nhau. Quan hệ bạn bè luôn là quan hệ hai chiều. Gọi một nhóm các thí sinh là nhóm bạn bè nếu như hai người bất kì trong nhóm này là bạn bè của nhau. (Một nhóm tùy ý ít hơn hai thí sinh cũng vẫn được coi là một nhóm bạn bè.) Số lượng các thí sinh của một nhóm bạn bè được gọi là cỡ của nó. Cho biết rằng, trong kì thi này, cỡ của một nhóm bạn bè có nhiều người nhất là một số chẵn. Chứng minh rằng có thể xếp tất cả các thí sinh vào hai phòng sao cho cỡ của nhóm bạn bè có nhiều người nhất trong phòng này cũng bằng cỡ của nhóm bạn bè có nhiều người nhất trong phòng kia.*

**Lời giải.** Ta gọi cỡ của một tập hợp $A$, kí hiệu là $c(A)$, là cỡ của nhóm bạn bè đông người nhất trong $A$. Gọi $M$ là nhóm bạn bè đông người nhất trong tập hợp $G$ tất cả các thí sinh, như vậy $c(M) = c(G) = 2m$ là số chẵn. Ta chỉ ra một cách phân hoạch $G$ thành hai tập hợp có cùng cỡ như sau.

Trước hết $A$ là một tập hợp $m$ thí sinh của $M$ và $B = G - A$. Như vậy $c(B) \ge m \ge c(A)$. Chừng nào $c(B) \ge c(A) + 2$ ta chuyển một thí sinh của $M$ từ $B$ sang $A$. Mỗi lần như vậy cỡ của $B$ giảm không quá $1$ và cỡ của $A$ tăng đúng $1$. Do đó, ta có thể thực hiện được việc điều chỉnh này cho tới khi $c(B) = c(A)$ hoặc $c(B) = c(A) + 1$.

Trong trường hợp $c(B) = c(A) + 1$ ta thực hiện tiếp việc điều chỉnh mới bằng cách xét tất cả nhóm bạn bè $B_1, B_2, \ldots, B_s$ gồm $c(B)$ người trong $B$. Nếu tồn tại $B_i$ và $m \in M - A$ sao cho $m \notin B_i$ thì tập hợp $A \cup \{m\}$ và $B - \{m\}$ là hai tập hợp có cùng cỡ $c(A) + 1$.

Nếu $m \in B_i$ với mọi $B_i$ và $m \in M - A$ thì $B_i - (M - A)$ luôn khác tập rỗng vì $B_i$ có ít nhất $m + 1$ phần tử còn $M - A$ chỉ có nhiều nhất $m$ phần tử. Xuất phát từ $C = \varnothing$, ta chọn một phần tử của $B_i - (M - A)$ vào $C$, với $B_i$ là nhóm bạn bè nào đó có $c(B)$ người trong tập hợp $B - C$. Quá trình kết thúc khi thu được một tập hợp $C$ sao cho $c(B - C) = c(B) - 1 = c(A)$.

Ta chứng minh $c(A \cup C) = c(A)$. Thật vậy, xét một nhóm bạn bè $Q$ tùy ý trong $A \cup C$. Do mỗi phần tử của $C$ là bạn bè của mọi phần tử $M - A$, cho nên $Q \cup (M - A)$ là một nhóm bạn bè trong $G$ và do đó:

$$c(G) = 2m \ge |Q \cup (M - A)| = |Q| + (2m - |A|) \Rightarrow |A| \ge |Q|.$$

Vậy $B - C$ và $A \cup C$ là phân hoạch của $G$ thành hai tập hợp có cùng cỡ (đpcm). $\square$

### Bài 4

*Trong tam giác $ABC$, đường phân giác của góc $BCA$ cắt lại đường tròn ngoại tiếp tam giác tại $R$, cắt đường trung trực của $BC$ tại $P$, và cắt đường trung trực của $AC$ tại $Q$. Trung điểm của $BC$ là $S$ và trung điểm của $AC$ là $T$. Chứng minh rằng tam giác $RPS$ và tam giác $RQT$ có diện tích bằng nhau.*

**Lời giải** *(Bạn đọc tự vẽ hình).* Do góc $ACR$ bằng góc $BCR$ cho nên hai tam giác vuông $CTQ$ và $CSP$ đồng dạng với nhau. Do đó ta có:

$$\frac{TQ}{CQ} = \frac{SP}{CP} \quad \text{và} \quad \widehat{TQC} = \widehat{SPC} \Rightarrow TQ \cdot QR = SP \cdot PR$$

và $\widehat{TQR} = \widehat{SPR}$, suy ra $S_{SPR} = S_{QTR}$ (đpcm). $\square$

### Bài 5

*Cho trước $a$ và $b$ là hai số nguyên dương. Chứng minh rằng nếu số $(4ab - 1)$ là ước số của $(4a^2 - 1)^2$ thì $a = b$.*

**Lời giải.** Phản chứng. Giả sử tồn tại cặp hai số nguyên dương $(a, b)$ sao cho $(4ab - 1)$ là ước số của $(4a^2 - 1)^2$ và $a \ne b$ thì ta sẽ gọi các cặp số như vậy là *cặp xấu* và giả sử $(a, b)$ là cặp xấu có tổng $2a + b$ nhỏ nhất.

Do $(4b^2 - 1)^2 \equiv (4b^2 - (4ab)^2)^2 \equiv 16b^4(4a^2 - 1)^2 \equiv 0 \pmod{4ab - 1}$ nên $(b, a)$ cũng là cặp xấu, vậy $2a + b \le 2b + a$ suy ra $a < b$ (do $a \ne b$). Do $(4a^2 - 1)^2$ chia $4a$ dư $1$, còn $(4ab - 1)$ chia $4a$ dư $3$, nên số $\dfrac{(4a^2 - 1)^2}{4ab - 1}$ là số chia $4a$ dư $3$, do đó tồn tại số nguyên dương $c$ sao cho:

$$4ac - 1 = \frac{(4a^2 - 1)^2}{4ab - 1}.$$

Vậy $(a, c)$ cũng là cặp xấu. Từ $a < b$ và $4ac - 1 = \dfrac{(4a^2 - 1)^2}{4ab - 1}$ ta có $c < b$, khi đó $2a + c < 2a + b$, mâu thuẫn với giả thiết $(a, b)$ là cặp xấu có tổng $2a + b$ nhỏ nhất (đpcm). $\square$

### Bài 6

*Cho $n$ là một số nguyên dương. Xét $S = \{(x, y, z) : x, y, z \in \{0, 1, \ldots, n\}, \; x + y + z > 0\}$ như là một tập hợp gồm $(n + 1)^3 - 1$ điểm trong không gian 3-chiều. Hãy xác định số nhỏ nhất có thể các mặt phẳng mà hợp của chúng chứa tất cả các điểm của $S$ nhưng không chứa điểm $(0, 0, 0)$.*

**Lời giải.** Ta thấy $3n$ mặt phẳng $x = i$, $y = i$ và $z = i$ ($i = 1, \ldots, n$) chứa tất cả các điểm của $S$ và không chứa điểm $(0, 0, 0)$. Như vậy số mặt phẳng cần tìm không vượt quá $3n$.

Để chứng tỏ số mặt phẳng cần tìm đúng bằng $3n$, ta chứng minh bổ đề sau:

**Bổ đề.** *Xét đa thức $k$ biến $P(x_1, x_2, \ldots, x_k)$. Nếu $P$ triệt tiêu tại các điểm của tập hợp $S = \{(a_1, a_2, \ldots, a_k) : a_i \in \{0, 1, \ldots, n\}, a_1 + a_2 + \cdots + a_k > 0\}$ và không triệt tiêu tại điểm $(0, 0, \ldots, 0)$ thì $P$ có bậc không nhỏ hơn $kn$.*

*Chứng minh.* Quy nạp theo $k$. Dễ thấy đúng với $k = 0$. Giả sử đúng cho $k - 1$, ta chứng minh đúng cho $k$.

Nếu đa thức $k$ biến $P(x_1, \ldots, x_{k-1}, x)$ thoả mãn điều kiện của bổ đề, ta chia $P(x_1, \ldots, x_{k-1}, x)$ cho $x(x - 1)\cdots(x - n)$ được thương $Q(x_1, \ldots, x_{k-1}, x)$ và dư $R(x_1, \ldots, x_{k-1}, x)$. Viết lại $R$ theo lũy thừa của $x$:

$$R(x_1, \ldots, x_{k-1}, x) = R_n(x_1, \ldots, x_{k-1})x^n + \cdots + R_0(x_1, \ldots, x_{k-1}) \qquad (*)$$

Ta chứng minh $R_n(x_1, \ldots, x_{k-1})$ thoả mãn điều kiện của bổ đề với $k - 1$ biến:

a) $T(x) = R(0, \ldots, 0, x)$ có bậc không vượt quá $n$ và triệt tiêu tại $x = 1, 2, \ldots, n$. Do $T(0) = R(0, \ldots, 0) \ne 0$, nên $T(0)$ kéo theo $T(x)$ có bậc đúng $n$, suy ra $R_n(0, \ldots, 0) \ne 0$.

b) Với mọi bộ $(a_1, \ldots, a_{k-1}) \in \{0, 1, \ldots, n\}^{k-1}$ có tổng dương, $R(a_1, \ldots, a_{k-1}, x)$ triệt tiêu tại $n + 1$ điểm $x = 0, 1, \ldots, n$, nên đồng nhất bằng $0$, suy ra $R_n(a_1, \ldots, a_{k-1}) = 0$.

Theo giả thiết quy nạp, $\deg R_n \ge (k - 1)n$, nên $\deg R \ge kn$, do đó $\deg P \ge \deg R \ge kn$. Bổ đề được chứng minh.

Bây giờ giả sử $N$ mặt phẳng $a_i x + b_i y + c_i z + d_i = 0$ chứa tất cả các điểm của $S$ nhưng không chứa $(0, 0, 0)$. Xét đa thức

$$P(x, y, z) = \prod_{i=1}^N (a_i x + b_i y + c_i z + d_i).$$

Đa thức này có bậc $N$ và thoả mãn giả thiết của bổ đề với $k = 3$, nên $N = \deg P \ge 3n$ (đpcm). $\square$
