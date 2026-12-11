---
layout: thtt_article
title: "Dùng bất đẳng thức Côsi để tìm cực trị trong hình học"
slug: "02-dung-bat-dang-thuc-cosi-de-tim-cuc-tri-trong-hinh-hoc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Hữu Bình"
issue: 208
month: "10"
year: 1994
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/208/02-dung-bat-dang-thuc-cosi-de-tim-cuc-tri-trong-hinh-hoc/
---

Trong hình học, bài toán cực trị thường yêu cầu tìm hình thỏa mãn một tính chất cho trước sao cho một đại lượng (độ dài đoạn thẳng, số đo góc, diện tích, …) đạt giá trị lớn nhất (GTLN) hoặc giá trị nhỏ nhất (GTNN). Một công cụ hiệu quả cho học sinh lớp 8 THCS là **bất đẳng thức Côsi** dưới dạng $\left(\dfrac{x + y}{2}\right)^2 \ge xy$ hay $(x + y)^2 \ge 4xy$, thường vận dụng theo sáu dạng sau:

### 1. Tìm giá trị nhỏ nhất
- **Dạng 1:** $(x + y)^2 \ge 4xy$ hoặc $x^2 + y^2 \ge 2xy$.
- **Dạng 2:** $\dfrac{(x + y)^2}{xy} \ge 4$.
- **Dạng 3:** Nếu tích $xy$ không đổi thì tổng $x + y$ nhỏ nhất khi và chỉ khi $x = y$.

### 2. Tìm giá trị lớn nhất
- **Dạng 4:** $4xy \le (x + y)^2$ hoặc $2xy \le x^2 + y^2$.
- **Dạng 5:** $\dfrac{xy}{(x + y)^2} \le \dfrac{1}{4}$.
- **Dạng 6:** Nếu tổng $x + y$ không đổi thì tích $xy$ lớn nhất khi và chỉ khi $x = y$.

Đẳng thức xảy ra khi $x = y$; trừ các dạng 1 và 4, các dạng còn lại yêu cầu $x, y > 0$. Dưới đây là các ví dụ minh họa trong chương trình lớp 8.

---

### Bài toán 1

**Đề bài:** Cho $\triangle ABC$. Qua một điểm $M$ bất kì thuộc cạnh $AC$, kẻ các đường thẳng song song với hai cạnh kia, tạo thành với hai cạnh ấy một hình bình hành. Tìm vị trí của $M$ để hình bình hành ấy có diện tích lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-01-bdt-cosi-bt1.svg' | relative_url }}" alt="Hình minh họa Bài toán 1 — Hình bình hành BEMF nội tiếp tam giác ABC">
  <figcaption>Hình minh họa Bài toán 1</figcaption>
</figure>

**Giải:** Gọi hình bình hành tạo thành là $BEMF$, đặt $\operatorname{dt}(BEMF) = S'$, $\operatorname{dt}(ABC) = S$ (không đổi). Cần tìm GTLN của $S'$.

Kẻ đường cao $AK \perp BC$, $AK$ cắt $EM$ tại $H$. Ta có:

$$S' = EM \cdot HK, \qquad S = \frac{1}{2} BC \cdot AK \implies \frac{S'}{S} = 2 \cdot \frac{EM}{BC} \cdot \frac{KH}{AK}.$$

Đặt $MA = x$, $MC = y$. Theo định lí Talet:

$$\frac{EM}{BC} = \frac{x}{x + y}, \qquad \frac{HK}{AK} = \frac{y}{x + y} \implies \frac{S'}{S} = \frac{2xy}{(x + y)^2}.$$

Áp dụng bất đẳng thức Côsi dạng 5, ta được:

$$\frac{S'}{S} = \frac{2xy}{(x + y)^2} \le \frac{1}{2} \implies \max S' = \frac{1}{2} S.$$

Đẳng thức xảy ra khi $x = y$, tức là $M$ là trung điểm của $AC$.

Khai thác bài toán 1: từ $\dfrac{S'}{S} \le \dfrac{1}{2}$ suy ra $\dfrac{S}{S'} \ge 2$. Nếu $S'$ không đổi còn $S$ thay đổi thì $\min \dfrac{S}{S'} = 2$, dẫn tới Bài toán 2.

---

### Bài toán 2

**Đề bài:** Cho hình bình hành $BEMF$. Dựng cát tuyến qua $M$ cắt các cạnh của góc $B$ tạo thành một tam giác có diện tích nhỏ nhất. *(Diễn đạt khác: Cho góc $B$ khác góc bẹt và điểm $M$ nằm trong góc; dựng cát tuyến qua $M$ cắt hai cạnh của góc $B$ tạo thành một tam giác có diện tích nhỏ nhất.)*

**Giải:** Xét tỉ số

$$\frac{S}{S'} = \frac{(x + y)^2}{2xy} \ge 2$$

(theo bất đẳng thức Côsi dạng 1). Dấu bằng xảy ra khi $x = y$, tức $M$ là trung điểm của đoạn cát tuyến $AC$.

*Cách giải khác:* Dựng cát tuyến qua $M$ cắt hai cạnh góc $B$ tại $A, C$ sao cho $M$ là trung điểm $AC$. Một cát tuyến bất kì khác qua $M$ tạo với cát tuyến này hai tam giác nhỏ; so sánh diện tích hai tam giác đó cho thấy tam giác nằm trong $\triangle ABC$ có diện tích nhỏ hơn.

---

### Bài toán 3

**Đề bài:** Trong các hình thang $ABCD$ ($BC \parallel AD$) có diện tích $S$ không đổi, $E$ là giao điểm hai đường chéo. Ở hình thang nào thì $\triangle ABE$ có diện tích lớn nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-02-bdt-cosi-bt3.svg' | relative_url }}" alt="Hình minh họa Bài toán 3 — Hình thang ABCD với hai đường chéo cắt nhau tại E">
  <figcaption>Hình minh họa Bài toán 3</figcaption>
</figure>

**Giải:** Dễ thấy $\operatorname{dt}(ABE) = \operatorname{dt}(CDE)$, đặt giá trị chung này là $S'$; đặt $\operatorname{dt}(CEB) = S_1$, $\operatorname{dt}(AED) = S_2$.

Trước hết ta chứng minh $S'^2 = S_1 S_2$. Thật vậy:

$$\frac{S_1}{S'} = \frac{EC}{EA}, \qquad \frac{S'}{S_2} = \frac{EC}{EA} \implies \frac{S_1}{S'} = \frac{S'}{S_2} \implies S'^2 = S_1 S_2 \qquad (1).$$

Đặt $BC = x$, $AD = y$. Qua $C$ kẻ đường thẳng song song với $BD$, cắt đường thẳng $AD$ tại $K$. Khi đó $DK = BC = x$ và $\operatorname{dt}(ACK) = \operatorname{dt}(ABCD) = S$. Vì $\triangle ACK$ đồng dạng với $\triangle CEB$ và $\triangle AED$ nên:

$$\frac{S_1}{S} = \left(\frac{BC}{AK}\right)^2 = \frac{x^2}{(x + y)^2}, \qquad \frac{S_2}{S} = \left(\frac{AD}{AK}\right)^2 = \frac{y^2}{(x + y)^2} \qquad (2).$$

Từ $(1)$ và $(2)$ suy ra:

$$\left(\frac{S'}{S}\right)^2 = \frac{S_1}{S} \cdot \frac{S_2}{S} = \frac{x^2 y^2}{(x + y)^4} \implies \frac{S'}{S} = \frac{xy}{(x + y)^2}.$$

Theo bất đẳng thức Côsi dạng 5, $\dfrac{S'}{S} \le \dfrac{1}{4}$, nên $\max S' = \dfrac{1}{4} S$. Dấu bằng xảy ra khi $x = y$, tức là hình thang $ABCD$ là hình bình hành.

---

### Bài toán 4

**Đề bài:** Cho $\triangle ABC$ vuông cân có cạnh huyền $BC = a$. Các điểm $D, E$ lần lượt thuộc các cạnh $AB, AC$. Vẽ $DH$ và $EK$ vuông góc với $BC$ ($H, K \in BC$). Tính diện tích lớn nhất của hình thang $DEKH$ khi $D$ và $E$ thay đổi trên $AB$ và $AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-03-bdt-cosi-bt4.svg' | relative_url }}" alt="Hình minh họa Bài toán 4 — Hình thang DEKH trong tam giác vuông cân ABC">
  <figcaption>Hình minh họa Bài toán 4</figcaption>
</figure>

**Giải:** Gọi $\operatorname{dt}(DEKH) = S$. Do $\triangle BDH$ và $\triangle CEK$ vuông cân nên $DH = BH$, $EK = KC$. Do đó:

$$2S = (DH + EK) \cdot HK = (BH + KC) \cdot HK.$$

Vì tổng $(BH + KC) + HK = BC = a$ không đổi nên theo bất đẳng thức Côsi dạng 6, tích $(BH + KC) \cdot HK$ lớn nhất khi và chỉ khi:

$$BH + KC = HK = \frac{a}{2}.$$

Khi đó $\max S = \dfrac{1}{2} \cdot \dfrac{a}{2} \cdot \dfrac{a}{2} = \dfrac{a^2}{8}$, đạt được với mọi hình thang $DEKH$ có đường cao $HK = \dfrac{a}{2}$ (có vô số hình thang như vậy).

---

### Bài toán 5

**Đề bài:** Cho đoạn thẳng $AB$ và đường thẳng $d$ song song với nhau. Tìm điểm $M$ ($M$ và $d$ nằm khác phía đối với $AB$) sao cho các tia $MA, MB$ tạo với đường thẳng $d$ một tam giác có diện tích nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-04-bdt-cosi-bt5.svg' | relative_url }}" alt="Hình minh họa Bài toán 5 — Tam giác MCD tạo bởi các tia MA, MB và đường thẳng d">
  <figcaption>Hình minh họa Bài toán 5</figcaption>
</figure>

**Giải:** Gọi $C, D$ là giao điểm của các tia $MA, MB$ với $d$; đặt $\operatorname{dt}(MCD) = S$. Gọi $MH, MK$ lần lượt là các đường cao của $\triangle MAB$ và $\triangle MCD$. Đặt $MH = x$, $AB = a$ (không đổi), $HK = h$ (không đổi).

Vì $AB \parallel CD$ nên:

$$\frac{AB}{CD} = \frac{MH}{MK} = \frac{x}{x + h} \implies CD = \frac{a(x + h)}{x}.$$

Suy ra:

$$S = \frac{1}{2} CD \cdot MK = \frac{a}{2} \cdot \frac{(x + h)^2}{x} = \frac{a}{2} \cdot \frac{x^2 + 2hx + h^2}{x} = \frac{a}{2}\left(x + 2h + \frac{h^2}{x}\right).$$

Do $a, h$ không đổi, $S$ nhỏ nhất khi $x + \dfrac{h^2}{x}$ nhỏ nhất. Hai số dương $x$ và $\dfrac{h^2}{x}$ có tích không đổi bằng $h^2$, nên theo bất đẳng thức Côsi dạng 3, tổng của chúng nhỏ nhất khi và chỉ khi $x = \dfrac{h^2}{x}$, tức $x = h$.

Vậy có vô số điểm $M$ thỏa mãn; tập hợp của chúng là đường thẳng $d'$ đối xứng với $d$ qua đường thẳng $AB$.

---

### Bài toán 6

**Đề bài:** Cho điểm $A$ nằm bên trong dải tạo bởi hai đường thẳng song song $d$ và $d'$. Dựng điểm $B \in d$, điểm $C \in d'$ sao cho $\triangle ABC$ vuông ở $A$ và có diện tích nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/208/figures/fig-05-bdt-cosi-bt6.svg' | relative_url }}" alt="Hình minh họa Bài toán 6 — Tam giác vuông ABC có đỉnh B trên d và C trên d'">
  <figcaption>Hình minh họa Bài toán 6</figcaption>
</figure>

**Giải:** Gọi $H, K$ là hình chiếu của $A$ trên $d$ và $d'$. Đặt $\operatorname{dt}(ABC) = S$, $\widehat{HAB} = \widehat{ACK} = \alpha$, $AH = a$ (không đổi), $AK = b$ (không đổi).

Ta có $AB = \dfrac{a}{\cos\alpha}$, $AC = \dfrac{b}{\sin\alpha}$, nên:

$$S = \frac{ab}{2\sin\alpha\cos\alpha}.$$

Do đó $S$ nhỏ nhất khi và chỉ khi $2\sin\alpha\cos\alpha$ lớn nhất.

- *Theo kiến thức lớp 11:* $2\sin\alpha\cos\alpha = \sin 2\alpha \le 1$, dấu bằng xảy ra khi $2\alpha = 90^\circ \iff \alpha = 45^\circ$.
- *Theo kiến thức lớp 8 (dùng bất đẳng thức Côsi dạng 4):*

$$2\sin\alpha\cos\alpha \le \sin^2\alpha + \cos^2\alpha = 1 \implies \max(2\sin\alpha\cos\alpha) = 1.$$

Vậy $S$ nhỏ nhất $\iff \sin\alpha = \cos\alpha \iff \alpha = 45^\circ$. Bài toán có hai nghiệm hình.

*Cách giải khác:* Đặt $HB = x$, $KC = y$ rồi áp dụng định lí Pitago và bất đẳng thức $(a^2 + x^2)(b^2 + y^2) \ge (ab + xy)^2$ *(lưu ý: trong bản in có viết gọn $(a^2+x^2)(b^2)$, thực chất dùng tích $AB^2 \cdot AC^2 = (a^2 + x^2)(b^2 + y^2)$ cùng điều kiện $xy = ab$ từ $\triangle AHB \sim \triangle CKA$)*.

---

### Kinh nghiệm giải toán

1. **Nhận diện các đại lượng không đổi:** $\operatorname{dt}(ABC)$ ở bài 1; $\operatorname{dt}(BEMF)$ ở bài 2; $\operatorname{dt}(ABCD)$ ở bài 3; độ dài $BC$ ở bài 4; độ dài $AB$ và khoảng cách $h$ ở bài 5; các khoảng cách $a, b$ ở bài 6.
2. **Biểu thị đại lượng thay đổi theo biến phù hợp:** các độ dài $x, y$ ở bài 1, 2, 3; độ dài $x$ ở bài 5; góc $\alpha$ và $\sin\alpha, \cos\alpha$ ở bài 6.
3. **Biểu diễn trực tiếp hoặc gián tiếp:** ngoài việc tính trực tiếp diện tích $S$ (bài 4, 5, 6), có thể đánh giá gián tiếp thông qua tỉ số trung gian $\dfrac{S'}{S}$ (bài 1, 3) rồi áp dụng bất đẳng thức Côsi.

---

### Bài tập tự luyện

- **Bài toán 7:** Hãy nêu cách căng một sợi dây có độ dài $a$ thành ba đoạn sao cho chúng tạo với bức tường có sẵn thành một hình chữ nhật có diện tích lớn nhất.
- **Bài toán 8:** Cho $\triangle ABC$ vuông cân ở $A$, các điểm $E$ và $F$ lần lượt thuộc các cạnh $AB$ và $AC$ sao cho $AE = CF$. Xác định vị trí của $E$ và $F$ để tứ giác $BEFC$ có diện tích nhỏ nhất.
  *Hướng dẫn:* Đặt $AE = x$, $AF = y$, chú ý rằng $x + y$ không đổi.
- **Bài toán 9:** Giải bài toán 8 nếu thay *"tam giác vuông cân ở $A$"* bởi *"tam giác cân ở $A$"*.
- **Bài toán 10:** Cho hình vuông $ABCD$. Điểm $M$ thuộc đường chéo $BD$, $E$ và $F$ thứ tự là hình chiếu của $M$ trên $AB$ và $AD$. Điểm $M$ ở vị trí nào trên $BD$ thì $\triangle CEF$ có diện tích lớn nhất?
  *Hướng dẫn:* Chứng minh $\operatorname{dt}(CEF) = \operatorname{dt}(BEFD)$, đưa về bài toán 8.
- **Bài toán 11:** Cho hình bình hành $ABCD$, điểm $M$ cố định trên cạnh $BC$. Tìm điểm $N$ trên cạnh $AD$ sao cho tứ giác $MENF$ có diện tích lớn nhất ($E$ là giao của $AM$ và $BN$, $F$ là giao của $DM$ và $CN$).
  *Hướng dẫn:* Áp dụng kết quả của bài toán 3.
