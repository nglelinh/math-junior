---
layout: thtt_article
title: "Định lí hàm số sin, Định lí hàm số cosin và ứng dụng"
slug: "09-dinh-li-ham-so-sin-dinh-li-ham-so-cosin-va-ung-dung"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Trần Nam Dũng (TP. Hồ Chí Minh)"
issue: 251
month: "05"
year: 1998
magazine_pages: "18–20"
pages: "18–20"
lang: vi
permalink: /thtt/251/09-dinh-li-ham-so-sin-dinh-li-ham-so-cosin-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/251/photos/tim-hieu-sau-them.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học phổ thông — THTT Số 251">
</figure>

Các định lí hình học phẳng có thể chia làm hai nhóm chính: nhóm "aphin", tức là các định lí chỉ liên quan đến tỉ lệ giữa các đoạn thẳng như các định lí Thales, định lí Xeva, định lí Menelaus, định lí Pascal... và nhóm thứ hai liên quan đến các đại lượng metric, tức là đến số đo của các đoạn thẳng cũng như góc giữa hai đường thẳng, chẳng hạn định lí Pythagore, định lí hàm số sin, định lí hàm số cosin...

Trong bài này, chúng ta tìm hiểu thêm một số ứng dụng của hai định lí định lượng quan trọng là định lí hàm số sin và định lí hàm số cosin.

## 1. Mối quan hệ của hai định lí

### Từ định lí hàm số sin suy ra định lí hàm số cosin
Từ định lí hàm số sin, để chứng minh định lí hàm số cos, ta chỉ cần chứng minh rằng:
$$\sin^2 A = \sin^2 B + \sin^2 C - 2\sin B \sin C \cos A.$$

Thật vậy:
$$\sin^2 B + \sin^2 C - \sin^2 A = \frac{(1 - \cos 2B) + (1 - \cos 2C)}{2} - (1 - \cos^2 A)$$
$$= -\cos(B + C)\cos(B - C) + \cos^2 A = \cos A(\cos(B - C) + \cos A) = 2\cos A \sin B \sin C.$$

### Từ định lí hàm số cos suy ra định lí hàm số sin
Ta có $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$. Do đó:
$$\sin A = \sqrt{1 - \cos^2 A} = \sqrt{1 - \left(\frac{b^2 + c^2 - a^2}{2bc}\right)^2}$$
$$= \sqrt{\frac{(2bc + b^2 + c^2 - a^2)(2bc - b^2 - c^2 + a^2)}{4b^2 c^2}} = \frac{\sqrt{4p(p - a)(p - b)(p - c)}}{bc} = \frac{2S}{bc}.$$

Từ đó $\dfrac{\sin A}{a} = \dfrac{2S}{abc} = \dfrac{1}{2R}$ (đpcm).

### Định lí các chiếu
Từ định lí hàm số cos có thể suy ra định lí sau:
$$a = b\cos C + c\cos B, \qquad b = c\cos A + a\cos C, \qquad c = a\cos B + b\cos A.$$

*Chứng minh:* Theo định lí hàm số cos, ta có:
$$b\cos C + c\cos B = \frac{b(a^2 + b^2 - c^2)}{2ab} + \frac{c(a^2 + c^2 - b^2)}{2ac} = \frac{2a^2}{2a} = a \quad \text{(đpcm)}.$$

## 2. Định lí Euler

**Định lí.** *Cho tam giác $ABC$ nội tiếp trong đường tròn tâm $O$ bán kính $R$. $M$ là một điểm bất kì trong mặt phẳng của tam giác. Gọi $A_1, B_1, C_1$ lần lượt là hình chiếu của $M$ lên các cạnh $BC, CA, AB$ tương ứng. Thế thì diện tích của tam giác $A_1 B_1 C_1$ có thể tính theo công thức:*
$$S_1 = S(A_1 B_1 C_1) = \frac{1}{4} S \left|1 - \frac{d^2}{R^2}\right|,$$
*trong đó $S$ là diện tích tam giác $ABC$, $d$ là khoảng cách từ $M$ đến $O$.*

**Chứng minh.** Để đơn giản, ta chỉ xét trường hợp $M$ nằm trong tam giác $ABC$, các trường hợp khác xét tương tự.

Nối $AM$, cắt đường tròn tại điểm thứ hai $D$. Dễ thấy $\widehat{B_1 C_1 A_1} = \widehat{MBD}$. Và theo định lí hàm số sin thì:
$$\frac{MB}{\sin\widehat{ADB}} = \frac{MD}{\sin\widehat{MBD}}.$$

Do đó:
$$S_1 = \frac{1}{2} B_1 C_1 \cdot C_1 A_1 \cdot \sin\widehat{A_1 C_1 B_1} = \frac{1}{2} (MA \sin A)(MB \sin B) \sin\widehat{A_1 C_1 B_1}$$
$$= \frac{1}{2} MA \cdot MD \cdot \sin A \sin B \sin C = \frac{1}{4} |R^2 - OM^2| \frac{S}{R^2} = \frac{1}{4} S \left|1 - \frac{d^2}{R^2}\right|$$
(vì $MA \cdot MD = |R^2 - OM^2|$, phương tích của điểm $M$ đối với $O$, và $\sin A \sin B \sin C = \dfrac{abc}{8R^3} = \dfrac{S}{2R^2}$).

Định lí Euler là một trong những viên ngọc của hình học phẳng. Có nhiều cách chứng minh định lí này, nhưng trong bài này ta chỉ giới hạn ở cách chứng minh trên. Ta cũng nhận xét rằng kết quả của bài toán về **đường thẳng Simson**: *"Cho tam giác $ABC$, $M$ là một điểm bất kì trên đường tròn ngoại tiếp tam giác; thế thì hình chiếu của $M$ lên $BC, CA$ và $AB$ nằm trên một đường thẳng"*, suy ra trực tiếp từ định lí này.

## 3. Công thức Herong

### Công thức Herong cho tứ giác nội tiếp
Cho tứ giác $ABCD$ nội tiếp trong đường tròn có các cạnh lần lượt là $a, b, c, d$, $p = \dfrac{a + b + c + d}{2}$ là nửa chu vi. Thế thì diện tích của tứ giác được tính theo công thức:
$$S = \sqrt{(p - a)(p - b)(p - c)(p - d)}.$$

Ta chứng minh một công thức mạnh hơn: Trong một tứ giác bất kì với các cạnh $a, b, c, d$ thì:
$$S = \sqrt{(p - a)(p - b)(p - c)(p - d) - abcd \cos^2\left(\frac{A + C}{2}\right)}.$$

Thật vậy, theo định lí hàm số cos trong tam giác $ABD$ và $BCD$, ta có:
$$BD^2 = a^2 + d^2 - 2ad\cos A = b^2 + c^2 - 2bc\cos C.$$

Từ đó suy ra:
$$(a^2 + d^2 - c^2 - b^2)^2 = 4(ad\cos A - bc\cos C)^2. \qquad (1)$$

Ta có $S(ABCD) = \dfrac{1}{2}(ad\sin A + bc\sin C)$, do đó:
$$16S^2 = 4(ad\sin A + bc\sin C)^2. \qquad (2)$$

Cộng (1) và (2) vế theo vế, ta được:
$$16S^2 + (a^2 + d^2 - c^2 - b^2)^2 = 4(ad\cos A - bc\cos C)^2 + 4(ad\sin A + bc\sin C)^2$$
$$= 4\left(a^2 d^2 + b^2 c^2 - 2abcd(\cos A \cos C - \sin A \sin C)\right) = 4\left(a^2 d^2 + b^2 c^2 - 2abcd\cos(A + C)\right)$$
$$= 4(ad + bc)^2 - 16abcd\cos^2\left(\frac{A + C}{2}\right).$$

Do đó:
$$16S^2 = 4(ad + bc)^2 - (a^2 + d^2 - c^2 - b^2)^2 - 16abcd\cos^2\left(\frac{A + C}{2}\right)$$
$$= 16(p - a)(p - b)(p - c)(p - d) - 16abcd\cos^2\left(\frac{A + C}{2}\right),$$
từ đó suy ra đpcm.

Khi tứ giác $ABCD$ nội tiếp, ta có $\dfrac{A + C}{2} = \dfrac{\pi}{2}$ và ta thu được công thức Herong cho tứ giác nội tiếp.

Đặc biệt, cho tứ giác $ABCD$ suy biến thành tam giác $ABC$ ($d = 0$) ta thu được công thức Herong cho tam giác:

### Công thức Herong cho tam giác
Cho tam giác $ABC$ có các cạnh lần lượt là $a, b, c$, $p = \dfrac{a + b + c}{2}$ là nửa chu vi. Thế thì diện tích của tam giác được tính theo công thức:
$$S = \sqrt{p(p - a)(p - b)(p - c)}.$$

## 4. Định lí Stewart và hệ quả

**Định lí Stewart.** *Cho tam giác $ABC$ có các cạnh tương ứng là $a, b, c$. $M$ là một điểm nằm trên cạnh $BC$ sao cho $\dfrac{MB}{MC} = \dfrac{m}{n}$. Thế thì ta có:*
$$(m + n)AM^2 = nb^2 + mc^2 - \frac{mna^2}{m + n}.$$

**Chứng minh.** Áp dụng định lí hàm số cos cho tam giác $ABM$ và $ACM$ ta được:
$$AB^2 = MB^2 + MA^2 - 2 AM \cdot MB \cos\widehat{AMB}, \qquad (3)$$
$$AC^2 = MC^2 + MA^2 - 2 AM \cdot MC \cos\widehat{AMC}. \qquad (4)$$

Nhân (3) với $n$ và (4) với $m$ rồi cộng lại, chú ý là $\cos\widehat{AMB} = -\cos\widehat{AMC}$ và $n \cdot MB = m \cdot MC$, ta được:
$$mc^2 + nb^2 = n \cdot MB^2 + m \cdot MC^2 + (m + n)MA^2.$$

Lại chú ý là $MB = \dfrac{ma}{m + n}$, $MC = \dfrac{na}{m + n}$. Từ đẳng thức cuối cùng ta suy ra đpcm.

Từ định lí Stewart có thể rút ra các hệ quả quan trọng sau:

### Công thức tính độ dài đường trung tuyến
Giả sử $M$ là trung điểm của $BC$, khi đó $\dfrac{MB}{MC} = \dfrac{1}{1}$ và ta có công thức:
$$m_a^2 = \frac{2b^2 + 2c^2 - a^2}{4}.$$

### Công thức tính độ dài đường phân giác
Giả sử $AD$ là phân giác góc $A$. Ta có theo tính chất đường phân giác: $\dfrac{DB}{DC} = \dfrac{c}{b}$. Do đó từ định lí Stewart ta rút ra công thức:
$$l_a^2 = bc\left(1 - \frac{a^2}{(b + c)^2}\right).$$

## 5. Một số ví dụ áp dụng

### Bài toán 1 *(Đề thi vô địch toán Tây Ban Nha 1990)*
Cho tam giác $ABC$. Gọi $AM$ và $AD$ lần lượt là các đường trung tuyến và phân giác trong của góc $A$. Đường thẳng đối xứng với $AM$ qua phân giác $AD$ cắt $BC$ tại $N$. Chứng minh rằng:
$$\frac{BN}{CN} = \frac{AB^2}{AC^2}.$$

**Lời giải.** Vì hai tam giác $ABN$ và $ACN$ có cùng đường cao nên ta có:
$$\frac{BN}{CN} = \frac{S(ABN)}{S(ACN)}.$$

Mặt khác:
$$\frac{S(ABN)}{S(ACN)} = \frac{AB \cdot AN \cdot \sin\widehat{BAN}}{AC \cdot AN \cdot \sin\widehat{NAC}} = \left(\frac{c}{b}\right)\left(\frac{\sin\widehat{BAN}}{\sin\widehat{NAC}}\right) = \left(\frac{c}{b}\right)\left(\frac{\sin\widehat{MAC}}{\sin\widehat{MAB}}\right). \qquad (5)$$

Cuối cùng, áp dụng định lí hàm số sin vào các tam giác $MAC$ và $MAB$ ta được:
$$\sin\widehat{MAC} = \frac{MC\sin\widehat{AMC}}{b}, \qquad \sin\widehat{MAB} = \frac{MB\sin\widehat{AMB}}{c}.$$

Kết hợp với (5), chú ý là $MB = MC$ và $\sin\widehat{AMC} = \sin\widehat{AMB}$, ta suy ra điều phải chứng minh.

### Bài toán 2 *(Đề thi chọn đội tuyển ĐHTH TP. Hồ Chí Minh 1/1996)*
Cho tam giác $ABC$ không cân tại $A$. Gọi $A_1, B_1, C_1$ lần lượt là các điểm đối xứng với $A, B, C$ qua $BC, CA, AB$ tương ứng. Chứng minh rằng tam giác $A_1 B_1 C_1$ cân tại $A_1$ khi và chỉ khi $\sin B \sin C \cos A = \dfrac{1}{8}$.

**Lời giải.** Ta có theo định lí hàm số cos trong tam giác $A_1 B_1 C$:
$$A_1 B_1^2 = b^2 + a^2 - 2ab\cos(3C) = b^2 + a^2 - 2ab\cos C(4\cos^2 C - 3)$$
$$= b^2 + a^2 - (b^2 + a^2 - c^2)(1 - 4\sin^2 C) = b^2 + a^2 - (b^2 + a^2 - c^2)\left(1 - \frac{c^2}{R^2}\right)$$
$$= c^2 + \frac{c^2}{R^2}(b^2 + a^2 - c^2).$$

Tương tự, $A_1 C_1^2 = b^2 + \dfrac{b^2}{R^2}(c^2 + a^2 - b^2)$. Vì vậy:
$$A_1 B_1 = A_1 C_1 \iff b^2 + \frac{b^2}{R^2}(c^2 + a^2 - b^2) = c^2 + \frac{c^2}{R^2}(b^2 + a^2 - c^2)$$
$$\iff (b^2 - c^2)\left(1 + \frac{a^2}{R^2}\right) = \frac{b^4 - c^4}{R^2}$$
$$\iff R^2 + a^2 = b^2 + c^2 \quad (\text{vì } b \ne c)$$
$$\iff R^2 = 2bc\cos A \iff R^2 = 8R^2 \sin B \sin C \cos A \iff \sin B \sin C \cos A = \frac{1}{8} \quad (\text{đpcm}).$$

## Bài tập tự luyện

Qua các định lí và các ví dụ trên đây, chúng ta thấy hai định lí hàm số sin và hàm số cos có những ứng dụng rất quan trọng trong việc giải các bài toán định lượng. Để hiểu sâu thêm về điều này, chúng ta hãy làm các bài tập sau:

1. **(Định lí hàm số cos mở rộng).** Trong tam giác $ABC$ ta có:
$$\operatorname{cotg} A = \frac{b^2 + c^2 - a^2}{4S}.$$
2. Cho tam giác đều $ABC$. $M$ là một điểm bất kì trong mặt phẳng tam giác. Gọi $P, Q, R$ lần lượt là hình chiếu của $M$ lên các cạnh $BC, CA, AB$. Chứng minh rằng đại lượng $MA^2 + MB^2 + MC^2 - 2(MP^2 + MQ^2 + MR^2)$ không phụ thuộc vào vị trí của $M$.
3. Cho ba đường tròn $(O_1, r_1)$, $(O_2, r_2)$, $(O_3, r_3)$ đôi một tiếp xúc ngoài với nhau. Chứng minh rằng tồn tại đúng hai đường tròn bán kính $r$ và $R$ ($r < R$) tiếp xúc với cả ba đường tròn (ta coi rằng đường thẳng là đường tròn bán kính $\infty$) và ta có hệ thức:
$$\frac{1}{r} - \frac{1}{R} = \frac{1}{r_1} + \frac{1}{r_2} + \frac{1}{r_3}.$$
4. Cho tứ diện đều $ABCD$ cạnh $a$. Lấy $M, N, P, Q$ lần lượt trên $AB, BC, CA, AD$ tương ứng. Chứng minh rằng chu vi tứ giác ghềnh $MNPQ$ không nhỏ hơn $2a$. Dấu bằng xảy ra khi nào?
