---
layout: thtt_article
title: "Giải bài Chào IMO 2007 – Đợt 3 (Bài I-11 – I-15)"
slug: "11-giai-bai-chao-imo-2007-dot-3"
section: "Giải bài Chào IMO 2007 – Đợt 3"
author: "Nguyễn Đăng Phất, Phạm Thị Bạch Ngọc, Hồ Quang Vinh, Vũ Đình Hòa, Nguyễn Khắc Minh"
issue: 359
month: "05"
year: 2007
magazine_pages: "25–28, tiếp tr. 10"
pages: "25–28, 10"
lang: vi
permalink: /thtt/359/11-giai-bai-chao-imo-2007-dot-3/
---

### Bài I-11

*Gọi $A', B'$ và $C'$ tương ứng là chân các đường cao hạ từ các đỉnh $A, B$ và $C$ của tam giác $ABC$ không vuông. Gọi $D, E$ và $F$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $AB'C', BC'A'$ và $CA'B'$. Tính bán kính đường tròn ngoại tiếp tam giác $DEF$ theo $BC = a, CA = b$ và $AB = c$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/359/figures/imo-i11.svg' | relative_url }}" alt="Hình bài I-11 — Tam giác ABC, chân đường cao A', B', C' và tâm nội tiếp D, E, F">
  <figcaption>Hình bài I-11</figcaption>
</figure>

**Lời giải 1** *(Theo Nguyễn Ngọc Trung, 9A1, THCS Lâm Thao, Phú Thọ).* Đặt $\widehat{BAC} = 2\alpha$, $\widehat{CBA} = 2\beta$ và $\widehat{ACB} = 2\gamma$. Thế thì $0 < \alpha, \beta, \gamma < 90^\circ$ và ta có:

$$\widehat{C'A'B} = \widehat{CA'B'} = 2\alpha; \quad \widehat{A'B'C} = \widehat{AB'C'} = 2\beta; \quad \widehat{B'C'A} = \widehat{BC'A'} = 2\gamma.$$

Từ đó $\widehat{EA'B} = \widehat{FA'B'} = \widehat{BAI} = \alpha$ (trong đó $I$ là tâm đường tròn nội tiếp $\triangle ABC$) và $\widehat{A'BE} = \widehat{A'B'F} = \widehat{IBA} = \beta$. Suy ra $\triangle A'EB \sim \triangle A'FB' \sim \triangle AIB$. Từ đó:

$$\frac{A'E}{A'B} = \frac{A'F}{A'B'} = \frac{AI}{AB} \qquad (1).$$

Suy ra $\triangle A'EF \sim \triangle A'BB'$ (c.g.c) (2). Từ (1) và (2) ta được $\dfrac{EF}{BB'} = \dfrac{A'E}{A'B} = \dfrac{AI}{AB}$ và từ đó suy ra:

$$EF = \frac{BB'}{AB} AI = IA \sin 2\alpha \qquad (3).$$

Cũng từ (2) ta thấy $\widehat{EFA'} = \widehat{BB'A'} = 90^\circ - \widehat{CBA} = 90^\circ - 2\beta$. Từ đó $\widehat{IFE} = \widehat{IFA'} - \widehat{EFA'} = (\gamma + \alpha) - (90^\circ - 2\beta) = \beta = \widehat{CBE}$. Tương tự ta được $\widehat{IDE} = \widehat{IFE} = \beta$ và $\widehat{IDF} = \widehat{IEF} = \gamma$. Do đó $\widehat{EDF} = \beta + \gamma$ (4) (cũng vậy $\widehat{FED} = \gamma + \alpha$ và $\widehat{DFE} = \alpha + \beta$).

Kí hiệu $\rho$ là bán kính đường tròn ngoại tiếp tam giác $DEF$. Áp dụng định lí sin vào tam giác $DEF$, từ (3) và (4) ta được:

$$\rho = \frac{EF}{2\sin\widehat{EDF}} = \frac{EF}{2\sin(\beta + \gamma)} = \frac{IA\sin 2\alpha}{2\cos\alpha} = IA\sin\alpha = r,$$

trong đó $r$ là bán kính đường tròn $(I)$ nội tiếp tam giác $ABC$. Mặt khác $r = \dfrac{S}{p}$, trong đó $p$ và $S$ tương ứng là nửa chu vi và diện tích $\triangle ABC$. Từ đó ta được kết quả:

$$\rho = r = \frac{S}{p} = \sqrt{\frac{(p - a)(p - b)(p - c)}{p}} \qquad (5).$$

*Lưu ý:* Lập luận trên vẫn còn đúng cho trường hợp $ABC$ là một tam giác tù (vì định lí sin đúng cho mọi tam giác).

**Lời giải 2.** Gọi $M, N, P$ lần lượt là tiếp điểm của đường tròn $(I)$ nội tiếp tam giác $ABC$ trên các cạnh $BC, CA, AB$. Gọi $D'$ là đỉnh thứ tư của hình thoi $NIPD'$ có cạnh bằng $IN = IP = r$ và vuông góc với hai cạnh $AB, AC$ của góc $\widehat{BAC}$. Gọi $K = ND' \perp AB$ và $L = PD' \perp AC$, ta có $D'K = D'L = r|\cos\widehat{BAC}|$ (6).

Mặt khác $\triangle AB'C' \sim \triangle ABC$ theo tỉ số $k_1 = |\cos\widehat{BAC}|$. Do đó bán kính $r_1$ đường tròn nội tiếp $\triangle AB'C'$ thỏa mãn $r_1 = k_1 r$ (7). Đối chiếu (6) và (7) đồng thời để ý rằng $D'$ nằm trên tia phân giác $AI$ ta suy ra $D' \equiv D$, hay $NIPD$ là hình thoi. Tương tự $PIME$ và $MINF$ cũng là hình thoi. Suy ra $DPEMFN$ là lục giác có tất cả các cạnh bằng $r$ và các cặp cạnh đối song song bằng nhau, nên các đường chéo chính $MD, NE, PF$ đồng quy ở trung điểm chung $Q$. Vì vậy $\triangle DEF$ và $\triangle MNP$ đối xứng nhau qua tâm $Q$, suy ra $\triangle DEF = \triangle MNP$, do đó $\rho = r = \dfrac{S}{p}$. $\square$

*Nhận xét:* Tâm $Q$ đường tròn ngoại tiếp tam giác $DEF$ là trực tâm của tam giác $MNP$. Biểu dương các bạn Trịnh Ngọc Dương (Hà Nội), Hoàng Đức Hải, Lưu Văn Trung (Nghệ An), Từ Đức Phong (Gia Lai). — *Nguyễn Đăng Phất*

*(Ghi chú: Công ty Cổ phần XNK Bình Tây – BITEX, nhà phân phối chính thức máy tính CASIO tại Việt Nam, tài trợ cuộc thi Chào IMO 2007).*

### Bài I-12

*Cho số tự nhiên $n > 6$. Xét tất cả các số tự nhiên nằm trong khoảng $(n(n - 1); n^2)$ và nguyên tố cùng nhau với $n(n - 1)$. Chứng minh rằng ước chung lớn nhất của tất cả các số tự nhiên đó bằng $1$.*

**Lời giải.**

- *Trước hết ta chứng minh bổ đề:* Với $n$ là số tự nhiên ($n > 6$) luôn tồn tại số tự nhiên nằm trong khoảng $(1; n - 1)$ và nguyên tố cùng nhau với $n$.

Thật vậy:
- Nếu $n$ không chia hết cho $5$ thì chọn số $5$ thỏa mãn $1 < 5 < n - 1$ và $(n, 5) = 1$.
- Nếu $n \;\vdots\; 5$ thì $n = 5^t \cdot k$ với $k$ là số nguyên dương và $(k, 5) = 1$. Khi $k = 1$ thì chọn số $2$ thỏa mãn $1 < 2 < n - 1$ và $(n, 2) = 1$. Khi $k > 1$, xét số $m = 5^t + k$, ta có $1 < m < n - 1$ và $(m, n) = 1$.

- *Trở lại bài toán:* Theo bổ đề, luôn tồn tại số tự nhiên $p$ nhỏ nhất mà $1 < p < n - 1$ và $(p, n) = 1$. Khi đó $(n^2 - p, n) = (p, n) = 1$; $(n^2 - p, n - 1) = (p - 1, n - 1)$ và $n$ chia hết cho tất cả các ước nguyên tố của $p - 1$. Từ đó, do $(n, n - 1) = 1$ nên $(n - 1, p - 1) = 1$. Suy ra $(n^2 - p, n(n - 1)) = 1$. Điều này chứng tỏ luôn tìm được số tự nhiên thuộc khoảng $(n(n - 1) + 1; n^2)$ mà nguyên tố với $n(n - 1)$.

Gọi $q$ là số tự nhiên nhỏ nhất mà $1 < q < n$ sao cho $(n(n - 1) + q, n(n - 1)) = 1$. Xét hai số $n(n - 1) + 1$ và $n(n - 1) + q$ đều thuộc $(n(n - 1); n^2)$ và nguyên tố cùng nhau với $n(n - 1)$. Gọi $(n(n - 1) + q, n(n - 1) + 1) = d$ thì $(q - 1, n(n - 1) + 1) = d < q$. Nếu $d > 1$ thì $(n(n - 1) + d, n(n - 1)) = (d, n(n - 1)) = 1$, trái với cách chọn $q$. Vậy $d = 1$, tức là $(n(n - 1) + q, n(n - 1) + 1) = 1$. $\square$

*Nhận xét:* Tuyên dương hai bạn có lời giải tốt: Đặng Tuấn Anh, Hoàng Đức Hải (11A1, THPT chuyên Phan Bội Châu, Vinh, Nghệ An). — *Phạm Thị Bạch Ngọc*

### Bài I-13

*Hãy tìm tất cả các hàm số $f$ xác định trên tập số thực $\mathbb{R}$, lấy giá trị trong $\mathbb{R}$, và thỏa mãn hệ thức*

$$f(x - y) + f(xy) = f(x) - f(y) + f(x)\cdot f(y) \qquad (1)$$

*với mọi số thực $x, y$.*

**Lời giải.** Trong (1) thay $x = y = 0$ ta thấy $2f(0) = f^2(0)$. Suy ra $f(0) = 0$ hoặc $f(0) = 2$.

- *Trường hợp 1:* $f(0) = 0$. Thay $x = 0$ vào (1), thu được $f(-y) = -f(y)$ với mọi $y \in \mathbb{R}$ (2). Trong (1) thay $y$ bởi $-y$ và để ý đến (2) ta được:

$$f(x + y) - f(xy) = f(x) + f(y) - f(x)\cdot f(y) \qquad (3).$$

Cộng (1) và (3) theo vế, ta đi đến $f(x - y) + f(x + y) = 2f(x)$ với mọi $x, y \in \mathbb{R}$ (4). Từ (4) thay $x = y$ và lưu ý $f(0) = 0$ thu được $f(2x) = 2f(x)$. Vậy (4) trở thành $f(x - y) + f(x + y) = f(2x)$, từ đây suy ra $f(x + y) = f(x) + f(y)$ với mọi $x, y \in \mathbb{R}$ (5). Nghĩa là $f$ là hàm cộng tính trên $\mathbb{R}$. Kết hợp với (3) ta thấy $f(xy) = f(x)\cdot f(y)$ với mọi $x, y \in \mathbb{R}$ (6). Từ (5) và (6) với $f(0) = 0$, ta được $f(x) = 0$ và $f(x) = x$.

- *Trường hợp 2:* $f(0) = 2$. Thay $x = 0$ vào (1), ta được $f(-y) + 2 = 2 - f(y) + 2f(y)$, hay $f(-y) = f(y)$. Trong (1) thay $y$ bởi $-y$ và lưu ý $f(-y) = f(y)$, ta có $f(x + y) + f(xy) = f(x) - f(y) + f(x)\cdot f(y)$ (7). Từ (1) và (7) suy ra $f(x - y) = f(x + y)$ với mọi $x, y \in \mathbb{R}$. Từ đó suy ra $f$ là hàm hằng, tức $f(x) = 2$.

Thử lại, dễ thấy ba hàm số $f(x) = 0$, $f(x) = 2$, $f(x) = x$ là tất cả các hàm cần tìm thỏa mãn đề bài. $\square$

*Nhận xét:* Các bạn có lời giải tốt đến từ Hà Nội, Hưng Yên, Nam Định, Nghệ An. — *Hồ Quang Vinh*

### Bài I-14

*Một lớp học có $15$ học sinh nam và $15$ học sinh nữ. Vào ngày $8$ tháng $3$, một số học sinh nam đã gọi điện thoại chúc mừng một số học sinh nữ. Biết rằng ta có thể phân chia tất cả các học sinh của lớp một cách duy nhất thành $15$ cặp sao cho mỗi cặp đều gồm một học sinh nam và một học sinh nữ mà học sinh nam đó đã gọi điện thoại chúc mừng. Hỏi có tối đa bao nhiêu cuộc điện thoại đã được gọi?*

**Lời giải.** Giả sử $15$ bạn nam là $a_1, a_2, \dots, a_{15}$ và $15$ bạn nữ là $b_1, b_2, \dots, b_{15}$, cách ghép cặp duy nhất là $(a_i, b_i)$ ($1 \le i \le 15$). Với mỗi cuộc gọi $(a_i, b_j)$ ($i \ne j$, $1 \le i, j \le 15$) ta cho ứng với tập con gồm hai phần tử $\{i, j\}$. Dễ thấy ứng với mỗi tập con hai phần tử $\{i, j\}$ ($i \ne j$) này chỉ có không quá $1$ cuộc gọi, vì giả sử ứng với $\{i, j\}$ có $2$ cuộc gọi $(a_i, b_j)$ và $(a_j, b_i)$ thì ta có cách ghép cặp thứ hai $\{(a_k, b_k) \mid k \ne i, k \ne j\} \cup \{(a_i, b_j), (a_j, b_i)\}$, đây là điều vô lí.

Như vậy số cuộc gọi không vượt quá $15 + C_{15}^2 = 120$.

Mặt khác, nếu người $a_i$ chỉ gọi cho đúng $i$ người $b_1, b_2, \dots, b_i$ ($1 \le i \le 15$) thì cách gọi này cho ta đúng một cách ghép $(a_i, b_i)$ mà thôi, và tổng số các cuộc gọi là $1 + 2 + \dots + 15 = \dfrac{15 \cdot 16}{2} = 120$. Tóm lại số các cuộc gọi nhiều nhất là $120$. $\square$

*Nhận xét:* Biểu dương Nguyễn Ngọc Trung (Phú Thọ), Hoàng Đức Hải (Nghệ An), Trần Như Ngọc (Đắk Lắk). — *Vũ Đình Hòa*

### Bài I-15

*Hãy chỉ ra tất cả các cách tô tất cả các số tự nhiên bởi ba màu xanh, đỏ, vàng sao cho trong mỗi cách tô, các điều kiện sau được đồng thời thỏa mãn:*
1) *Mỗi số tự nhiên được tô một màu và mỗi màu được dùng để tô vô số số tự nhiên;*
2) *Số $2$ không được tô màu xanh;*
3) *Nếu số $a$ được tô màu xanh thì số $a + 1$ được tô màu đỏ hoặc màu vàng;*
4) *Nếu số $a$ được tô màu đỏ và số $b$ được tô màu vàng thì số $a + b$ được tô màu xanh.*

**Lời giải.** Trong phần trình bày dưới đây, khi nói tới số ta hiểu đó là số tự nhiên.

- *Xét một cách tô màu thỏa mãn các điều kiện của đề bài.* Trước hết, từ 3) và 4), bằng phản chứng dễ dàng suy ra hai số liên tiếp không được tô cùng một màu. Từ 4) và 1), cũng bằng phản chứng, dễ dàng chứng minh được $0$ được tô màu xanh. Từ đó suy ra $1$ được tô màu đỏ hoặc màu vàng. Không mất tổng quát, giả sử $1$ được tô màu đỏ. Khi đó, vì $2$ không được tô màu xanh (theo 2)) nên $2$ phải được tô màu vàng. Suy ra $3$ được tô màu xanh (do $3 = 1 + 2$) (*).

Tiếp theo, gọi $a$ là số nhỏ thứ hai được tô màu đỏ ($1$ là số nhỏ nhất có tính chất vừa nêu). Ta sẽ chứng minh $a$ là số chẵn. Thật vậy, giả sử ngược lại $a = 2b + 1$, với $b > 1$. Khi đó tất cả các số từ $3$ đến $2b - 1$ không được tô màu đỏ và $2b$ được tô màu xanh. Suy ra $2b - 1$ được tô màu vàng, dẫn tới $2b - 2$ được tô màu xanh, và do đó $2b - 3$ được tô màu vàng. Tiếp tục quá trình suy luận đó, ta được $4$ phải được tô màu xanh, và do đó $3$ sẽ không được tô màu xanh (do 3)), mâu thuẫn với (*). Vậy $a$ chẵn.

Đặt $q = a - 1$ ($q$ là số lẻ lớn hơn $1$). Hiển nhiên mỗi số $n$ được biểu diễn duy nhất dưới dạng $n = kq + r$, với $0 \le r < q$. Bằng quy nạp theo $k$, dễ dàng chứng minh được rằng:
- Tất cả các số $n = kq + r$, mà $r = 0$ hoặc $r$ là số lẻ khác $1$, đều được tô màu xanh;
- Tất cả các số $n = kq + 1$ đều được tô màu đỏ;
- Tất cả các số $n = kq + r$, mà $r$ là số chẵn khác $0$, đều được tô màu vàng.

- *Ngược lại,* với $q$ là một số lẻ bất kì lớn hơn $1$, tô tất cả các số tự nhiên theo cách:
  - Tô màu xanh tất cả các số $n = kq + r$, $0 \le r < q$, mà $r = 0$ hoặc $r$ là số lẻ khác $1$;
  - Tô màu đỏ (hoặc vàng) tất cả các số $n = kq + 1$;
  - Tô màu vàng (hoặc đỏ) tất cả các số $n = kq + r$, $0 < r < q$, mà $r$ là số chẵn khác $0$.

Dễ dàng kiểm tra được rằng cách tô màu nêu trên thỏa mãn tất cả các điều kiện của đề bài. Vậy tất cả các cách tô màu thỏa mãn đề bài chính là các cách tô màu vừa mô tả ở trên.

*Nhận xét:* Do sơ suất, trong đề bài ra còn thiếu điều kiện 3). Ban tổ chức cuộc thi "Hello IMO 2007" thành thật xin lỗi bạn đọc. — *Nguyễn Khắc Minh*

> *Đây là đợt cuối cùng của cuộc thi Chào IMO 2007. Mời các bạn đón xem kết quả cuộc thi trong số 360 (6.2007).*
