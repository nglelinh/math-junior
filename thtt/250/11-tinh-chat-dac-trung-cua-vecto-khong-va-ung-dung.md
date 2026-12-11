---
layout: thtt_article
title: "Tính chất đặc trưng của véctơ không và ứng dụng"
slug: "11-tinh-chat-dac-trung-cua-vecto-khong-va-ung-dung"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phạm Công Minh (Hải Dương)"
issue: 250
month: "04"
year: 1998
magazine_pages: "21–23"
pages: "21–23"
lang: vi
permalink: /thtt/250/11-tinh-chat-dac-trung-cua-vecto-khong-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/250/photos/tim-hieu-sau-them.webp' | relative_url }}" alt="Tìm hiểu sâu thêm toán học phổ thông">
</figure>

Trong tập hợp véctơ, có một phần tử đặc biệt: véctơ không $\overrightarrow{AA} = \vec{0}$. Véctơ không có môđun bằng $0$ và có hướng tùy ý. Muốn chứng minh véctơ $\overrightarrow{AB}$ là véctơ không ta chỉ cần chứng minh véctơ $\overrightarrow{AB}$ thỏa mãn một trong các tính chất:

- i) $|\overrightarrow{AB}| = 0$.
- ii) $\overrightarrow{AB}$ có hai hướng phân biệt.

Đó là các tính chất đặc trưng của véctơ không. Trong quá trình giải toán véctơ, lớp bài toán quy về chứng minh véctơ $\vec{v} = \vec{0}$ cũng khá phổ biến. Ở bài viết này tôi muốn khai thác tính chất đặc trưng của véctơ không để giải toán. Ta hãy bắt đầu xét một bài toán quen thuộc:

## Bài toán 1

Cho ngũ giác đều $ABCDE$ có tâm $O$. Chứng minh:
$$\vec{v} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OE} = \vec{0}.$$

### Giải

**Cách 1.** Từ giả thiết $ABCDE$ đều nên $OA$ là trục đối xứng của $B$ và $E$, của $D$ và $C$. Do đó:
$$m\overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OE}, \qquad k\overrightarrow{OA} = \overrightarrow{OC} + \overrightarrow{OD}.$$

Vậy $\vec{v} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OE} = \overrightarrow{OA}(1 + m + k)$. Chứng minh tương tự ta cũng được $\vec{v} = \overrightarrow{OB}(1 + m + k)$. Do đó $\vec{v}$ cộng tuyến với hai véctơ không cộng tuyến, nên $\vec{v} = \vec{0}$.

**Cách 2.** Vì $ABCDE$ đều nên:
$$\overrightarrow{OA} + \overrightarrow{OB} = k\overrightarrow{OD}\; (k < 0), \quad \overrightarrow{OB} + \overrightarrow{OC} = k\overrightarrow{OE}, \quad \overrightarrow{OC} + \overrightarrow{OD} = k\overrightarrow{OA}, \quad \overrightarrow{OD} + \overrightarrow{OE} = k\overrightarrow{OB}, \quad \overrightarrow{OE} + \overrightarrow{OA} = k\overrightarrow{OC}.$$

Cộng từng vế của các đẳng thức trên, ta có $2\vec{v} = k\vec{v}$. Để ý rằng $k < 0$ nên $\vec{v}$ có hướng ngược với chính nó. Vậy $\vec{v} = \vec{0}$.

**Cách 3.** Từ giả thiết $ABCDE$ đều nên $AB \perp OD$ và $\overrightarrow{OA} + \overrightarrow{OB} = k\overrightarrow{OD}$, $\overrightarrow{OE} + \overrightarrow{OC} = m\overrightarrow{OD}$. Khi đó:
$$\vec{v} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OE} = k\overrightarrow{OD} + m\overrightarrow{OD} + \overrightarrow{OD} \Rightarrow \overrightarrow{AB}\cdot\vec{v} = \overrightarrow{AB}\cdot\overrightarrow{OD}\cdot(k + m + 1) = 0.$$

Chứng minh tương tự ta cũng có $\overrightarrow{BC}\cdot\vec{v} = 0$, mà $\overrightarrow{BC},\; \overrightarrow{AB}$ là hai véctơ không cộng tuyến, nên:
$$\begin{cases} \overrightarrow{AB}\cdot\vec{v} = 0 \\ \overrightarrow{BC}\cdot\vec{v} = 0 \end{cases} \Leftrightarrow \begin{cases} \overrightarrow{AB} \perp \vec{v} \\ \overrightarrow{BC} \perp \vec{v} \end{cases} \Rightarrow \vec{v} = \vec{0}.$$

**Cách 4.** Bây giờ ta suy nghĩ mạnh dạn hơn: Từ giả thiết $ABCDE$ đều $\Rightarrow OA = OB = OC = OD = OE$ nên:
$$\overrightarrow{OA}\cdot\vec{v} = OA^2 + OA^2\cos(\overrightarrow{OA}, \overrightarrow{OB}) + OA^2\cos(\overrightarrow{OA}, \overrightarrow{OC}) + OA^2\cos(\overrightarrow{OA}, \overrightarrow{OD}) + OA^2\cos(\overrightarrow{OA}, \overrightarrow{OE}) = OA^2\left(1 + 2\cos\frac{2\pi}{5} + 2\cos\frac{4\pi}{5}\right).$$

Chứng minh tương tự ta cũng có $\overrightarrow{OB}\cdot\vec{v} = OB^2\left(1 + 2\cos\dfrac{2\pi}{5} + 2\cos\dfrac{4\pi}{5}\right)$. Do đó $\overrightarrow{OA}\cdot\vec{v} = \overrightarrow{OB}\cdot\vec{v} \Leftrightarrow \overrightarrow{AB}\cdot\vec{v} = 0 \Leftrightarrow \overrightarrow{AB} \perp \vec{v}$. Suy luận tương tự ta cũng có $\overrightarrow{BC} \perp \vec{v}$. Mà $A, B, C$ không thẳng hàng nên $\vec{v} = \vec{0}$.

Điều thú vị bất ngờ là ta tìm được một bài toán mới — chứng minh:
- $1 + 2\cos\dfrac{2\pi}{5} + 2\cos\dfrac{4\pi}{5} = 0$
- $4\cos^2\dfrac{2\pi}{5} + 2\cos\dfrac{2\pi}{5} - 1 = 0$
- $4\sin^2\dfrac{\pi}{10} + 2\sin\dfrac{\pi}{10} - 1 = 0$
- $\cos\dfrac{2\pi}{5} = \dfrac{\sqrt{5} - 1}{4}$, $\sin\dfrac{\pi}{10} = \dfrac{\sqrt{5} - 1}{4}$.

Rồi ta cũng có kết luận về các giá trị $\cos\dfrac{\pi}{10},\; \sin\dfrac{\pi}{5},\; \cos\dfrac{\pi}{5},\; \sin\dfrac{3\pi}{10},\; \cos\dfrac{3\pi}{10}\dots$

**Cách 5.** Xét phép quay tâm $O$, góc quay $\dfrac{2\pi}{5}$. Ta có $A \mapsto B$, $B \mapsto C$, $C \mapsto D$, $D \mapsto E$, $E \mapsto A$. Như thế $Q_O^{2\pi/5}(\vec{v}) = \vec{v}$. Vậy $\vec{v}$ có hai hướng phân biệt nên $\vec{v} = \vec{0}$.

Rõ ràng với các ý tưởng trên ta có thể mở rộng lời giải cho đa giác đều $2n + 1$ cạnh. Nhưng vấn đề đặt ra là: Khai thác tính chất đặc trưng của véctơ không để giải các dạng toán nào? Để sáng tỏ, ta hãy theo dõi các bài toán tiếp theo.

## Bài toán 2

Cho $\triangle ABC$. Gọi $O$ là tâm đường tròn nội tiếp. Chứng minh:
$$a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} = \vec{0}.$$

**Giải.** Đặt $\vec{v} = a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC}$. Ta có:
$$\begin{aligned}
\overrightarrow{OA}\cdot\vec{v} &= a\cdot OA^2 + b\cdot\overrightarrow{OB}\cdot\overrightarrow{OA} + c\cdot\overrightarrow{OC}\cdot\overrightarrow{OA} \\
&= OA\bigl(a\cdot OA + b\cdot OB\cos(\overrightarrow{OB}, \overrightarrow{OA}) + c\cdot OC\cos(\overrightarrow{OC}, \overrightarrow{OA})\bigr) \\
&= OA\left(a\cdot OA + b\cdot OB\cos\left(\pi - \frac{A}{2} - \frac{B}{2}\right) + c\cdot OC\cos\left(\pi - \frac{A}{2} - \frac{C}{2}\right)\right) \\
&= OA\left(a\cdot OA - b\cdot OB\cos\frac{A + B}{2} - c\cdot OC\cos\frac{A + C}{2}\right) \\
&= OA\left(a\cdot OA - b\cdot OB\sin\frac{C}{2} - c\cdot OC\sin\frac{B}{2}\right) \\
&= 2R\cdot OA\left(\sin A\cdot\frac{r}{\sin\frac{A}{2}} - \sin B\cdot\frac{r}{\sin\frac{B}{2}}\sin\frac{C}{2} - \sin C\cdot\frac{r}{\sin\frac{C}{2}}\sin\frac{B}{2}\right) \\
&= 4R\cdot OA\cdot r\left(\cos\frac{A}{2} - \cos\frac{B}{2}\sin\frac{C}{2} - \cos\frac{C}{2}\sin\frac{B}{2}\right) \\
&= 4R\cdot OA\cdot r\left(\cos\frac{A}{2} - \sin\frac{B + C}{2}\right) = 0.
\end{aligned}$$

Vậy $\overrightarrow{OA} \perp \vec{v}$. Chứng minh tương tự ta cũng có $\overrightarrow{OB} \perp \vec{v}$. Nhưng $O, A, B$ không thẳng hàng, do đó $\vec{v} = \vec{0}$. Với ý tưởng trên cũng dễ dàng đạt được lời giải của bài toán: *Gọi $I$ là tâm đường tròn bàng tiếp góc $ACB$ của $\triangle ABC$. Chứng minh $a\overrightarrow{IA} + b\overrightarrow{IB} - c\overrightarrow{IC} = \vec{0}$.*

## Bài toán 3

Gọi $K, E, F$ là hình chiếu vuông góc của trọng tâm $G$ của $\triangle ABC$ trên các cạnh $BC, CA, AB$. Chứng minh:
$$a^2\overrightarrow{GK} + b^2\overrightarrow{GE} + c^2\overrightarrow{GF} = \vec{0}.$$

**Giải.** Gọi $AH, BM, CN$ là các đường cao của $\triangle ABC$. Áp dụng định lí Talét ta có:
$$a^2\overrightarrow{GK} + b^2\overrightarrow{GE} + c^2\overrightarrow{GF} = \vec{0} \Leftrightarrow a^2\overrightarrow{AH} + b^2\overrightarrow{BM} + c^2\overrightarrow{CN} = \vec{0}.$$

Đặt $\vec{v} = a^2\overrightarrow{AH} + b^2\overrightarrow{BM} + c^2\overrightarrow{CN}$. Ta có:
$$\begin{aligned}
\overrightarrow{AH}\cdot\vec{v} &= \overrightarrow{AH}\cdot\bigl(a^2\overrightarrow{AH} + b^2\overrightarrow{BM} + c^2\overrightarrow{CN}\bigr) \\
&= AH\bigl(a^2\cdot AH + b^2\cdot BM\cos(\overrightarrow{AH}, \overrightarrow{BM}) + c^2\cdot CN\cos(\overrightarrow{CN}, \overrightarrow{AH})\bigr) \\
&= AH\cdot 2R\cdot 2\operatorname{dt}(ABC)(\sin A - \sin B\cos C - \sin C\cos B) \\
&= AH\cdot 4R\cdot\operatorname{dt}(ABC)\bigl(\sin A - \sin(B + C)\bigr) = 0.
\end{aligned}$$

Vậy $\overrightarrow{AH} \perp \vec{v}$. Chứng minh tương tự ta cũng có $\overrightarrow{BM} \perp \vec{v}$. Nhưng $\overrightarrow{AH}, \overrightarrow{BM}$ không cộng tuyến nên $\vec{v} = \vec{0}$.

## Bài toán 4

Cho $M$ là một điểm tùy ý trong $\triangle ABC$. Chứng minh:
$$\operatorname{dt}(MBC)\overrightarrow{MA} + \operatorname{dt}(MCA)\overrightarrow{MB} + \operatorname{dt}(MAB)\overrightarrow{MC} = \vec{0}.$$

**Giải.** Kí hiệu các góc $\widehat{AMB} = M_3,\; \widehat{AMC} = M_2,\; \widehat{BMC} = M_1$. Đặt $\vec{v} = \operatorname{dt}(MBC)\overrightarrow{MA} + \operatorname{dt}(MCA)\overrightarrow{MB} + \operatorname{dt}(MAB)\overrightarrow{MC}$. Ta có:
$$\begin{aligned}
\overrightarrow{MA}\cdot\vec{v} &= \frac{1}{2}MA^2\cdot MB\cdot MC\bigl(\sin M_1 + \sin M_2\cos M_3 + \sin M_3\cos M_2\bigr) \\
&= \frac{1}{2}MA^2\cdot MB\cdot MC\bigl(\sin M_1 + \sin(M_2 + M_3)\bigr) \\
&= \frac{1}{2}MA^2\cdot MB\cdot MC\bigl(\sin M_1 + \sin(2\pi - M_1)\bigr) = 0.
\end{aligned}$$

Vậy $\overrightarrow{MA} \perp \vec{v}$. Chứng minh tương tự ta cũng có $\overrightarrow{MB} \perp \vec{v}$. Nhưng $A, B, M$ không thẳng hàng nên $\vec{v} = \vec{0}$.

Cũng bằng phương pháp này ta dễ dàng chứng minh được:
$$\operatorname{dt}(NBC)\overrightarrow{NA} + \operatorname{dt}(NCA)\overrightarrow{NB} - \operatorname{dt}(NAB)\overrightarrow{NC} = \vec{0}$$
với $N$ là điểm ở ngoài $\triangle ABC$ và ở miền trong góc $ACB$.

## Bài toán 5

Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Chứng minh:
$$\sin 2A\cdot\overrightarrow{OA} + \sin 2B\cdot\overrightarrow{OB} + \sin 2C\cdot\overrightarrow{OC} = \vec{0}.$$

**Giải.** Đặt $\vec{v} = \sin 2A\cdot\overrightarrow{OA} + \sin 2B\cdot\overrightarrow{OB} + \sin 2C\cdot\overrightarrow{OC}$. Ta có:
$$\begin{aligned}
\vec{v}\cdot\overrightarrow{OA} &= R^2\bigl(\sin 2A + \sin 2B\cos(\overrightarrow{OA}, \overrightarrow{OB}) + \sin 2C\cos(\overrightarrow{OA}, \overrightarrow{OC})\bigr) \\
&= R^2(\sin 2A + \sin 2B\cos 2C + \sin 2C\cos 2B) \\
&= R^2\bigl(\sin 2A + \sin(2B + 2C)\bigr) \\
&= R^2\bigl(\sin 2A + \sin(2\pi - 2A)\bigr) = 0.
\end{aligned}$$

*Chú ý:* Nếu $\triangle ABC$ có một góc tù, bài toán vẫn đúng. Chứng minh tương tự ta cũng có $\vec{v}\cdot\overrightarrow{OB} = 0$. Nhưng $A, B, O$ không thẳng hàng nên $\vec{v} = \vec{0}$.

Đến đây chúng ta đã rõ, việc sử dụng các tính chất đặc trưng của véctơ không để chứng minh đẳng thức véctơ $\vec{v} = \vec{0}$ là cố gắng chứng minh $\vec{v}$ có hai hướng phân biệt hoặc có môđun bằng $0$. Cái khó là tạo ra tình thế để $\vec{v}$ phải lộ rõ cái tính "ba phải" của nó. Điều thú vị bất ngờ là khi cái tính "ba phải", "thích chiều nào quay chiều đó" của véctơ $\vec{v}$ được khẳng định thì cả khối lượng công việc cần chứng minh đã được giải quyết xong. Bây giờ ta hãy xem thêm một tình huống nữa.

## Bài toán 6

Cho $\triangle ABC$ không vuông, $H$ là trực tâm. Chứng minh:
$$\frac{a}{\cos A}\overrightarrow{HA} + \frac{b}{\cos B}\overrightarrow{HB} + \frac{c}{\cos C}\overrightarrow{HC} = \vec{0}.$$

**Giải.** Đặt $\vec{v} = \dfrac{a}{\cos A}\overrightarrow{HA} + \dfrac{b}{\cos B}\overrightarrow{HB} + \dfrac{c}{\cos C}\overrightarrow{HC}$.

Bây giờ phải cố gắng chứng minh $\vec{v}$ có cái tính "ba phải". Ta thử chọn phương án $\vec{v}\cdot\overrightarrow{BC}$ (vì $\overrightarrow{HA} \perp \overrightarrow{BC}$):
$$\begin{aligned}
\vec{v}\cdot\overrightarrow{BC} &= \frac{b}{\cos B}\overrightarrow{HB}\cdot\overrightarrow{BC} + \frac{c}{\cos C}\overrightarrow{HC}\cdot\overrightarrow{BC} \\
&= 2R\cdot BC\left(\frac{\sin B}{\cos B}HB\cos(\overrightarrow{HB}, \overrightarrow{BC}) + \frac{\sin C}{\cos C}HC\cos(\overrightarrow{HC}, \overrightarrow{BC})\right) \\
&= 2R\cdot BC\left(\frac{\sin B}{\cos B}HB(-\sin C) + \frac{\sin C}{\cos C}HC\sin B\right) \\
&= 2R\cdot BC\sin C\sin B\left(\frac{HC}{\cos C} - \frac{HB}{\cos B}\right).
\end{aligned}$$

Gọi $E$ là chân đường cao hạ từ $A$ xuống $BC$. Vì $\triangle ABC$ không vuông nên:
$$HB = \frac{HE}{\sin\widehat{HBC}} = \frac{HE}{\cos C}, \qquad HC = \frac{HE}{\sin\widehat{HCB}} = \frac{HE}{\cos B} \quad \text{(tức } \frac{HC}{\cos C} - \frac{HB}{\cos B} = 0\text{, thực chất } HB\cos C = HC\cos B \text{? Lưu ý bản gốc dùng } \frac{HA}{\cos A} = \frac{HB}{\cos B} = \frac{HC}{\cos C} = 2R\text{).}$$

Do đó $\dfrac{HC}{\cos C} - \dfrac{HB}{\cos B} = 0$. Vậy $\vec{v}\cdot\overrightarrow{BC} = 0$. Lí luận tương tự ta cũng có kết luận $\vec{v}\cdot\overrightarrow{AC} = 0$. Mà $A, B, C$ không thẳng hàng nên $\vec{v} = \vec{0}$. Ta cũng vui mừng nhận ra một kết luận mới:
$$\frac{HA}{\cos A} = \frac{HB}{\cos B} = \frac{HC}{\cos C}. \qquad (*)$$

Ta cũng có thể chứng minh $\vec{v} = \vec{0}$ bằng cách đặt vấn đề $\vec{v}\cdot\overrightarrow{HA}$ khi đã có kết luận $(*)$. Thật vậy, đặt $k = \dfrac{HA}{\cos A} = \dfrac{HB}{\cos B} = \dfrac{HC}{\cos C}$, ta có:
$$\begin{aligned}
\vec{v}\cdot\overrightarrow{HA} &= HA\left(\frac{a}{\cos A}HA + \frac{b}{\cos B}HB\cos(\overrightarrow{HB}, \overrightarrow{HA}) + \frac{c}{\cos C}HC\cos(\overrightarrow{HC}, \overrightarrow{HA})\right) \\
&= HA\cdot 2R\cdot k\bigl(\sin A - \sin B\cos C - \sin C\cos B\bigr) \\
&= HA\cdot 2R\cdot k\bigl(\sin A - \sin(B + C)\bigr) = 0.
\end{aligned}$$

Chứng minh tương tự ta cũng có $\vec{v}\cdot\overrightarrow{HB} = 0$, mà $H, B, A$ không thẳng hàng nên $\vec{v} = \vec{0}$.
