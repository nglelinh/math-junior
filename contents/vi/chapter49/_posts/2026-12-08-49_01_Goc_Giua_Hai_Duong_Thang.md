---
layout: post
title: "Góc giữa hai đường thẳng trong không gian"
chapter: '49'
order: 1
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Định nghĩa góc giữa hai đường thẳng chéo nhau trong không gian (từ 0° đến 90°) và cách tính bằng tịnh tiến hoặc tích vô hướng."
---

Trong mặt phẳng, hai đường thẳng không song song chắc chắn cắt nhau nên ta đo được góc ngay tại giao điểm. Nhưng trong không gian ba chiều, hai đường thẳng có thể **chéo nhau** (không cắt nhau cũng không song song). Để đo góc giữa chúng, ta chỉ cần dịch chuyển song song về cùng một điểm chung.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **góc giữa hai đường thẳng** $a$ và $b$ trong không gian ($0^\circ \le (a, b) \le 90^\circ$);
- chứng minh **hai đường thẳng vuông góc** trong không gian (kể cả khi chúng chéo nhau);
- tính góc giữa hai đường thẳng bằng phương pháp **tịnh tiến về tam giác** (dùng định lí cosin) hoặc **tích vô hướng của hai vectơ**.

</div>

## Bài toán mở đầu

Trong một khung giàn mái nhà bằng thép có dạng hình lập phương hoặc hình hộp chữ nhật $ABCD.A'B'C'D'$, một thanh giằng chéo chạy dọc theo đường chéo $AC$ ở mặt sàn dưới, còn một thanh giằng khác chạy dọc theo đường chéo $B'C$ hoặc $A'D$ ở mặt bên. Hai thanh thép này nằm ở hai mặt khác nhau và không hề chạm nhau.

**Câu hỏi:** Làm thế nào các kĩ sư đo và tính được góc giữa hai thanh thép chéo nhau đó, và vì sao góc giữa hai đường thẳng trong không gian không bao giờ vượt quá $90^\circ$?

## Trực giác và Khám phá

Hãy hình dung bạn đang cầm hai cây thước thẳng đặt lơ lửng trong không gian ở hai độ cao khác nhau. Nếu bạn giữ nguyên hướng của cây thước thứ nhất, rồi trượt song song cây thước thứ hai lên hoặc xuống cho đến khi hai cây thước **chạm vào nhau tại một điểm $O$**, thì hướng tương đối giữa chúng hoàn toàn không thay đổi!

Tại giao điểm $O$, hai đường thẳng cắt nhau tạo thành bốn góc (hai cặp góc đối đỉnh, tổng hai góc kề bù bằng $180^\circ$). Để góc giữa hai đường thẳng luôn xác định duy nhất, quy ước chọn **góc không tù** (tức góc nhọn hoặc góc vuông, từ $0^\circ$ đến $90^\circ$).

Trong thực hành giải toán, ta hiếm khi phải vẽ thêm đường phụ lơ lửng ngoài hình: mẹo hay nhất là chọn ngay một đường thẳng song song có sẵn trên hình (hoặc qua **trung điểm các cạnh** để tận dụng đường trung bình) sao cho chúng cắt nhau tại một đỉnh, rồi đặt vào một tam giác để tính góc.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc giữa hai đường thẳng).** Góc giữa hai đường thẳng $a$ và $b$ trong không gian, kí hiệu $(a, b)$, là góc giữa hai đường thẳng $a'$ và $b'$ cùng đi qua một điểm $O$ và lần lượt song song (hoặc trùng) với $a$ và $b$.

- Luôn có **$0^\circ \le (a, b) \le 90^\circ$**.
- Nếu $a \parallel b$ hoặc $a \equiv b$ thì $(a, b) = 0^\circ$.
- Nếu $(a, b) = 90^\circ$ thì ta nói $a$ và $b$ **vuông góc** với nhau, kí hiệu $a \perp b$.
</div>

<div class="textbook-statement" markdown="1">
**Liên hệ với tích vô hướng hai vectơ.** Nếu $\overrightarrow{u}, \overrightarrow{v}$ lần lượt là vectơ chỉ phương của $a, b$ thì:

$$\cos(a, b) = \lvert \cos(\overrightarrow{u}, \overrightarrow{v}) \rvert = \dfrac{\lvert \overrightarrow{u} \cdot \overrightarrow{v} \rvert}{\lvert \overrightarrow{u} \rvert \cdot \lvert \overrightarrow{v} \rvert}.$$

Đặc biệt, $a \perp b \iff \overrightarrow{u} \cdot \overrightarrow{v} = 0$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Kết luận góc giữa hai đường thẳng là góc tù:** Khi tính được góc trong tam giác là $\widehat{MPN} = 120^\circ$ (hoặc $\cos(\overrightarrow{u}, \overrightarrow{v}) = -\dfrac{1}{2}$), nhiều bạn ghi ngay góc giữa hai đường thẳng là $120^\circ$ — **sai**! Phải lấy góc bù $180^\circ - 120^\circ = 60^\circ$ (vì $0^\circ \le (a, b) \le 90^\circ$).
- **Nhầm vuông góc với cắt nhau:** Trong không gian, hai đường thẳng vuông góc với nhau **có thể cắt nhau hoặc chéo nhau** (ví dụ $AB \perp B'C'$ trong hình lập phương).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính góc bằng phép dời song song có sẵn).** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng chéo nhau $AB$ và $B'C'$, và góc giữa $AC$ và $B'D'$.

*Lời giải.*

- Vì $B'C' \parallel BC$ nên $(AB, B'C') = (AB, BC) = \widehat{ABC} = 90^\circ$. Vậy $AB \perp B'C'$.
- Vì $B'D' \parallel BD$ nên $(AC, B'D') = (AC, BD) = 90^\circ$ (hai đường chéo của hình vuông $ABCD$ vuông góc với nhau).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tam giác đều trong hình chóp).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông và tất cả các cạnh đều bằng $a$. Tính góc giữa hai đường thẳng $SA$ và $CD$.

*Lời giải.*

Vì $ABCD$ là hình vuông nên $CD \parallel AB$. Do đó:

$$(SA, CD) = (SA, AB) = \widehat{SAB}.$$

Vì $SA = SB = AB = a$, $\triangle SAB$ là tam giác đều, suy ra $\widehat{SAB} = 60^\circ$. Vậy $(SA, CD) = 60^\circ$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dựng đường trung bình và dùng định lí cosin — xử lí góc tù).** Cho tứ diện $ABCD$ có $AB = CD = a$. Gọi $M, N$ lần lượt là trung điểm của $BC$ và $AD$, biết $MN = \dfrac{a\sqrt{3}}{2}$. Tính góc giữa hai đường thẳng $AB$ và $CD$.

*Lời giải.*

Gọi $P$ là trung điểm của $AC$.
- Trong $\triangle ABC$, $PM$ là đường trung bình nên $PM \parallel AB$ và $PM = \dfrac{AB}{2} = \dfrac{a}{2}$.
- Trong $\triangle ACD$, $PN$ là đường trung bình nên $PN \parallel CD$ và $PN = \dfrac{CD}{2} = \dfrac{a}{2}$.

Suy ra $(AB, CD) = (PM, PN)$. Áp dụng định lí cosin trong $\triangle PMN$:

$$\cos\widehat{MPN} = \dfrac{PM^2 + PN^2 - MN^2}{2 \cdot PM \cdot PN} = \dfrac{\dfrac{a^2}{4} + \dfrac{a^2}{4} - \dfrac{3a^2}{4}}{2 \cdot \dfrac{a}{2} \cdot \dfrac{a}{2}} = \dfrac{-\dfrac{a^2}{4}}{\dfrac{a^2}{2}} = -\dfrac{1}{2}.$$

Suy ra $\widehat{MPN} = 120^\circ$. Vì góc giữa hai đường thẳng không vượt quá $90^\circ$, nên:

$$(AB, CD) = 180^\circ - 120^\circ = 60^\circ.$$
</div>

## Ứng dụng

- **Thiết kế giàn không gian và kết cấu thép:** Kĩ sư xây dựng phải kiểm tra góc giao nhau giữa các thanh chéo không đồng phẳng để gia công bản mã liên kết đúng góc thiết kế.
- **Đồ hoạ máy tính và lập trình 3D:** Để tính góc giữa hai đường tia sáng hoặc hai cạnh vật thể trong không gian $(x, y, z)$, máy tính chuẩn hoá hai vectơ chỉ phương rồi lấy trị tuyệt đối của tích vô hướng.
- **Đường bay và hàng không:** Hai đường bay ở hai mực bay khác nhau (chéo nhau theo chiều cao) vẫn xác định được góc cắt hướng trên bản đồ nhờ phép chiếu song song về cùng một mặt phẳng ngang.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa góc giữa các đường thẳng trong hình hộp chữ nhật]({{ site.baseurl }}/public/images/chapter49/ex_49_01_angle_lines_box.svg)

1. Cho hình hộp chữ nhật $ABCD.A'B'C'D'$. Tính góc giữa $AD$ và $B'C'$, và góc giữa $AB$ và $CC'$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $AD \parallel B'C'$ nên $(AD, B'C') = 0^\circ$.
- Vì $CC' \parallel BB'$ nên $(AB, CC') = (AB, BB') = \widehat{ABB'} = 90^\circ$.

</details>

2. Cho tứ diện đều $ABCD$ cạnh $a$. Tính góc giữa hai đường thẳng $AB$ và $BC$.

<details markdown="1">
<summary>Đáp án</summary>

$\triangle ABC$ là tam giác đều nên $(AB, BC) = \widehat{ABC} = 60^\circ$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tứ diện đều và quy tắc lấy góc nhọn giữa hai đường thẳng]({{ site.baseurl }}/public/images/chapter49/ex_49_01_tetra_angle.svg)

1. Trong Ví dụ 3, sau khi tính được $\widehat{MPN} = 120^\circ$, tại sao ta lại kết luận $(AB, CD) = 60^\circ$ thay vì $120^\circ$?

<details markdown="1">
<summary>Đáp án</summary>

Theo định nghĩa, góc giữa hai đường thẳng $PM$ và $PN$ cắt nhau tại $P$ là góc **nhọn hoặc vuông** trong bốn góc tạo thành (tức $0^\circ \le (PM, PN) \le 90^\circ$). Khi một góc bằng $120^\circ$ (góc tù), góc kề bù với nó bằng $180^\circ - 120^\circ = 60^\circ$, nên $(AB, CD) = 60^\circ$.

</details>

2. Khẳng định *"Nếu $(a, b) = 90^\circ$ thì $a$ và $b$ phải cắt nhau tại một điểm"* đúng hay sai? Hãy nêu một ví dụ minh hoạ trên hình lập phương $ABCD.A'B'C'D'$.

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Hai đường thẳng vuông góc vẫn có thể **chéo nhau**. Ví dụ trên hình lập phương $ABCD.A'B'C'D'$, hai đường thẳng $AA'$ và $BC$ chéo nhau nhưng $(AA', BC) = (BB', BC) = 90^\circ$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho tứ diện $ABCD$ có $AC = a$, $BD = a\sqrt{3}$. Gọi $M, N$ lần lượt là trung điểm của $AD$ và $BC$, biết $MN = a$. Chứng minh rằng $AC \perp BD$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $P$ là trung điểm của $AB$.
- $PM$ là đường trung bình $\triangle ABD \implies PM \parallel BD$ và $PM = \dfrac{BD}{2} = \dfrac{a\sqrt{3}}{2}$.
- $PN$ là đường trung bình $\triangle ABC \implies PN \parallel AC$ và $PN = \dfrac{AC}{2} = \dfrac{a}{2}$.

Ta có $PM^2 + PN^2 = \dfrac{3a^2}{4} + \dfrac{a^2}{4} = a^2 = MN^2$. Theo định lí Pythagore đảo, $\triangle PMN$ vuông tại $P$, suy ra $PM \perp PN$, hay $AC \perp BD$.

</details>

2. Cho tứ diện $OABC$ có $OA, OB, OC$ đôi một vuông góc và $OA = OB = OC = a$. Gọi $M$ là trung điểm của $BC$. Tính góc giữa hai đường thẳng $OM$ và $AB$ bằng phương pháp vectơ.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\overrightarrow{OM} = \dfrac{1}{2}(\overrightarrow{OB} + \overrightarrow{OC})$ và $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$.
Vì $OA, OB, OC$ đôi một vuông góc nên các tích vô hướng khác tên đều bằng $0$:

$$\overrightarrow{OM} \cdot \overrightarrow{AB} = \dfrac{1}{2}(\overrightarrow{OB} + \overrightarrow{OC}) \cdot (\overrightarrow{OB} - \overrightarrow{OA}) = \dfrac{1}{2}\overrightarrow{OB}^2 = \dfrac{a^2}{2}.$$

Lại có $OM = \dfrac{BC}{2} = \dfrac{a\sqrt{2}}{2}$ và $AB = a\sqrt{2}$. Do đó:

$$\cos(OM, AB) = \dfrac{\lvert \overrightarrow{OM} \cdot \overrightarrow{AB} \rvert}{OM \cdot AB} = \dfrac{\dfrac{a^2}{2}}{\dfrac{a\sqrt{2}}{2} \cdot a\sqrt{2}} = \dfrac{1}{2} \implies (OM, AB) = 60^\circ.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **góc giữa hai đường thẳng** $(a, b)$ và **góc giữa hai vectơ** $(\overrightarrow{u}, \overrightarrow{v})$ trong bảng sau:

| Tiêu chí | Góc giữa hai đường thẳng $(a, b)$ | Góc giữa hai vectơ $(\overrightarrow{u}, \overrightarrow{v})$ |
| :--- | :--- | :--- |
| Khoảng giá trị | $0^\circ \le (a, b) \le 90^\circ$ | $0^\circ \le (\overrightarrow{u}, \overrightarrow{v}) \le 180^\circ$ |
| Giá trị của $\cos$ | Luôn không âm ($\cos(a, b) \ge 0$) | Có thể âm (khi góc tù) |
| Khi đổi chiều một bên | Không đổi (đường thẳng không có hướng) | Đổi thành góc bù $180^\circ - \alpha$ |

Hãy giải thích vì sao trong công thức $\cos(a, b) = \lvert \cos(\overrightarrow{u}, \overrightarrow{v}) \rvert$ lại phải có dấu giá trị tuyệt đối.

<details markdown="1">
<summary>Đáp án</summary>

Vì một đường thẳng có tới hai vectơ chỉ phương ngược hướng nhau ($\overrightarrow{u}$ và $-\overrightarrow{u}$). Nếu chọn vectơ khiến $\cos(\overrightarrow{u}, \overrightarrow{v}) < 0$ (góc tù), thì việc lấy giá trị tuyệt đối $\lvert \cos(\overrightarrow{u}, \overrightarrow{v}) \rvert$ tự động chuyển góc tù đó về góc nhọn kề bù tương ứng, bảo đảm kết quả luôn nằm trong $[0^\circ; 90^\circ]$.

</details>

### Bậc 5: Khám phá mở rộng

Trong hình lập phương $ABCD.A'B'C'D'$ cạnh $a$, các đường chéo của hai mặt bên kề nhau như $AC$ và $A'D$ tạo với nhau góc $60^\circ$. Vậy hai **đường chéo không gian** cắt nhau tại tâm hình lập phương, chẳng hạn $AC'$ và $BD'$, tạo với nhau một góc bằng bao nhiêu độ? Hãy dùng định lí cosin hoặc tích vô hướng để tính $\cos(AC', BD')$ và ước lượng số đo góc đó.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng $AA'$ và $C'D'$.

<details>
<summary>Đáp án</summary>

Vì $C'D' \parallel CD$ (hoặc $A'B'$), nên $(AA', C'D') = (AA', A'B') = 90^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng $AC$ và $A'D$.

<details>
<summary>Đáp án</summary>

Vì $A'D \parallel B'C$, nên $(AC, A'D) = (AC, B'C) = \widehat{ACB'}$.
Trong $\triangle ACB'$, cả ba cạnh $AC, CB', AB'$ đều là đường chéo các mặt hình vuông bằng nhau nên $\triangle ACB'$ là **tam giác đều** $\implies \widehat{ACB'} = 60^\circ$. Vậy góc cần tìm là $60^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện đều $ABCD$ cạnh $a$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $CD$. Tính góc giữa hai đường thẳng $MN$ và $BC$ (hoặc chứng minh $AB \perp CD$).

<details>
<summary>Đáp án</summary>

Chứng minh $AB \perp CD$: Gọi $N$ là trung điểm $CD$. Vì $\triangle ACD$ và $\triangle BCD$ đều nên $AN \perp CD$ và $BN \perp CD$.
Mặt khác $\overrightarrow{AB} \cdot \overrightarrow{CD} = (\overrightarrow{AC} + \overrightarrow{CB}) \cdot \overrightarrow{CD} = \overrightarrow{AC}\cdot\overrightarrow{CD} + \overrightarrow{CB}\cdot\overrightarrow{CD} = -a^2\cos 60^\circ + a^2\cos 60^\circ = 0 \implies AB \perp CD$ (góc $90^\circ$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa:** $(a, b) = (a', b')$ với $a' \parallel a, b' \parallel b$ cùng đi qua một điểm, và luôn có $0^\circ \le (a, b) \le 90^\circ$.
- **Cách tính:** Đưa về cùng đỉnh bằng đường song song (hoặc đường trung bình) rồi dùng tam giác, hoặc dùng công thức vectơ $\cos(a, b) = \lvert \cos(\overrightarrow{u}, \overrightarrow{v}) \rvert$.
</div>
