---
layout: post
title: "Phép chiếu song song"
chapter: '48'
order: 5
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Khái niệm phép chiếu song song lên mặt phẳng, các tính chất bảo toàn thẳng hàng, song song, tỉ số đoạn thẳng và cách vẽ hình biểu diễn không gian."
---

Tại sao trên trang giấy phẳng $2$ chiều, ta lại vẽ mặt bàn hình vuông thành **hình bình hành** và chiếc bánh hình tròn thành **hình elip**? Đó chính là phép biến hình mang tên **phép chiếu song song** — giống hệt cách ánh nắng mặt trời buổi trưa chiếu bóng của một khung cửa sổ $3$D xuống nền sân phẳng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **phép chiếu song song** lên mặt phẳng chiếu $(P)$ theo phương chiếu $l$;
- phân biệt rõ những tính chất được **bảo toàn** (thẳng hàng, song song, trung điểm, trọng tâm, tỉ số độ dài hai đoạn cùng phương) và những yếu tố **không bảo toàn** (độ dài, góc vuông);
- vẽ đúng hình biểu diễn của các hình phẳng và khối hình không gian (hình lập phương, hình hộp, hình chóp, hình lăng trụ, hình tròn).

</div>

## Bài toán mở đầu

Vào một buổi sáng nắng đẹp, các tia nắng mặt trời chiếu xuống sân trường gần như song song với nhau. Một bạn học sinh cầm một khung dây thép hình vuông đặt nghiêng giữa trời nắng và nhìn xuống cái bóng của khung thép in trên mặt sân phẳng: cái bóng không còn bốn góc vuông và bốn cạnh bằng nhau nữa, mà biến thành một hình bình hành méo xiên! Tuy nhiên, nếu bạn ấy đánh dấu đúng điểm chính giữa của một cạnh khung thép, thì cái bóng của điểm đó vẫn nằm đúng chính giữa cạnh tương ứng của cái bóng hình bình hành!

Tại sao phép chiếu theo tia nắng song song lại làm méo góc vuông nhưng vẫn giữ nguyên trung điểm và tính song song?

**Câu hỏi:** Phép chiếu song song được định nghĩa như thế nào, và nó bảo toàn những tính chất hình học nào để ta dựa vào đó vẽ hình không gian trên mặt giấy?

## Trực giác và Khám phá

Hãy hình dung mặt đất phẳng là **mặt phẳng chiếu $(P)$**, và các tia nắng song song với một đường thẳng $l$ (cắt $(P)$) là **phương chiếu $l$**. Mỗi điểm $M$ lơ lửng trong không gian sẽ đổ bóng theo tia nắng song song với $l$ chạm xuống mặt đất tại điểm $M'$.

Nhờ tính chất của hai đường thẳng song song và định lí Thalès trong không gian, ta hiểu ngay cái gì giữ nguyên và cái gì thay đổi:
- **Giữ nguyên tính thẳng hàng và song song:** Bóng của một thanh thẳng luôn là một vạch thẳng (trừ trường hợp thanh chĩa thẳng theo đúng hướng tia nắng thì bóng thu lại thành một chấm!). Bóng của hai thanh song song sẽ nằm trong hai mặt phẳng tia nắng song song nhau, nên khi chạm xuống mặt đất $(P)$ sẽ tạo ra **hai vạch bóng song song** (hoặc trùng nhau).
- **Giữ nguyên tỉ số đoạn thẳng cùng phương:** Nếu một thanh thẳng chia làm $2$ đoạn $AM$ và $MB$ với tỉ lệ $1 : 2$, thì hai tia nắng đi qua $A, M, B$ song song nhau sẽ chia bóng $A'B'$ theo đúng tỉ lệ $1 : 2$ (theo định lí Thalès)! Nhờ đó **trung điểm** luôn chiếu thành **trung điểm**, và **trọng tâm** tam giác luôn chiếu thành **trọng tâm** tam giác ảnh.
- **Không giữ nguyên góc và độ dài tuyệt đối:** Tuỳ độ nghiêng của tia nắng, một cạnh dài $10\text{ cm}$ có thể đổ bóng dài $15\text{ cm}$ hoặc ngắn lại còn $3\text{ cm}$; góc vuông $90^\circ$ có thể bị kéo dãn thành $120^\circ$ hay ép nhọn thành $60^\circ$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép chiếu song song).** Cho mặt phẳng $(P)$ và đường thẳng $l$ cắt $(P)$. Với mỗi điểm $M$ trong không gian, đường thẳng đi qua $M$ và song song (hoặc trùng) với $l$ cắt $(P)$ tại điểm $M'$.

- Điểm $M'$ gọi là **hình chiếu song song** của điểm $M$ lên mặt phẳng $(P)$ theo phương $l$.
- Mặt phẳng $(P)$ gọi là **mặt phẳng chiếu**, đường thẳng $l$ gọi là **phương chiếu**.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Các đại lượng bảo toàn qua phép chiếu song song).** Xét các đường thẳng và đoạn thẳng không song song với phương chiếu $l$:

1. Phép chiếu song song biến ba điểm thẳng hàng thành ba điểm thẳng hàng và **không làm thay đổi thứ tự** ba điểm đó.
2. Biến đường thẳng thành đường thẳng, tia thành tia, đoạn thẳng thành đoạn thẳng.
3. Biến **hai đường thẳng song song** thành hai đường thẳng song song hoặc trùng nhau.
4. **Giữ nguyên tỉ số độ dài** của hai đoạn thẳng nằm trên cùng một đường thẳng hoặc trên hai đường thẳng song song:
   $$\frac{A'B'}{C'D'} = \frac{AB}{CD}.$$
   *(Hệ quả: trung điểm biến thành trung điểm; trọng tâm tam giác biến thành trọng tâm tam giác ảnh.)*
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc vẽ hình biểu diễn của một hình trong không gian:**

- **Hình tam giác, hình bình hành, hình chữ nhật, hình thoi, hình vuông:** biểu diễn bằng một tam giác hoặc một hình bình hành (giữ nguyên tính song song và tỉ số các đoạn trên hai cạnh song song).
- **Hình thang:** biểu diễn bằng một hình thang có cùng tỉ số độ dài hai đáy.
- **Hình tròn:** biểu diễn bằng một **hình elip** (tâm đường tròn biến thành tâm elip, đường kính biến thành đường kính của elip).
- Các cạnh nhìn thấy vẽ **nét liền**, các cạnh bị che khuất vẽ **nét đứt**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai nhầm lẫn hay gặp khi làm bài phép chiếu song song!**

1. **Cho rằng phép chiếu song song bảo toàn tâm ngoại tiếp hoặc trực tâm:** Sai! Tâm đường tròn ngoại tiếp (giao đường trung trực) và trực tâm (giao đường cao) đều phụ thuộc vào **góc vuông**, mà phép chiếu song song **không bảo toàn góc vuông** nên hai tâm này không giữ nguyên! Chỉ có **trọng tâm $G$** và **tâm đối xứng** (giao hai đường chéo hình bình hành) là luôn được bảo toàn!
2. **Quên trường hợp đường thẳng song song phương chiếu $l$:** Nếu một đoạn thẳng $AB$ song song với phương chiếu $l$, hình chiếu của cả đoạn $AB$ thu gọn lại thành **một điểm duy nhất**!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tỉ số đoạn thẳng qua phép chiếu song song).** Cho đoạn thẳng $AB$ không song song với phương chiếu $l$. Điểm $M$ nằm trên đoạn $AB$ sao cho $AM = \dfrac{2}{5}AB$. Gọi $A', B', M'$ lần lượt là hình chiếu song song của $A, B, M$ lên mặt phẳng $(P)$ theo phương $l$. Biết độ dài đoạn ảnh $A'B' = 25\text{ cm}$, tính độ dài $A'M'$ và $M'B'$.

**Lời giải.**
- Vì $A, M, B$ thẳng hàng theo thứ tự đó và $AB$ không song song với $l$, nên $A', M', B'$ thẳng hàng theo đúng thứ tự đó ($M'$ nằm giữa $A'$ và $B'$).
- Vì phép chiếu song song giữ nguyên tỉ số độ dài các đoạn trên cùng đường thẳng:
  $$\frac{A'M'}{A'B'} = \frac{AM}{AB} = \frac{2}{5}.$$
- Suy ra:
  $$A'M' = \frac{2}{5} \cdot 25 = 10\text{ cm}, \qquad M'B' = A'B' - A'M' = 25 - 10 = 15\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hình chiếu song song của hình thang).** Cho hình thang $ABCD$ có hai đáy $AB \parallel CD$ và $AB = 3CD$. Biết mặt phẳng $(ABCD)$ không song song với phương chiếu $l$. Hỏi hình chiếu song song $A'B'C'D'$ của $ABCD$ lên mặt phẳng $(P)$ theo phương $l$ là hình gì, và tỉ số $\dfrac{A'B'}{C'D'}$ bằng bao nhiêu?

**Lời giải.**
- Vì $AB \parallel CD$ (và không song song với phương chiếu $l$) nên hình chiếu $A'B'$ và $C'D'$ song song với nhau (chúng không thể trùng nhau vì mặt phẳng $(ABCD)$ không song song với $l$).
- Vì hai đoạn $AB$ và $CD$ nằm trên hai đường thẳng song song nên phép chiếu song song bảo toàn tỉ số độ dài của chúng:
  $$\frac{A'B'}{C'D'} = \frac{AB}{CD} = 3.$$
- Vì $A'B' \parallel C'D'$ và $A'B' \ne C'D'$, hình chiếu $A'B'C'D'$ là một **hình thang** có đáy lớn gấp $3$ lần đáy nhỏ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vẽ hình biểu diễn đường cao của tam giác đều trong không gian).** Trong hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$, $SH$ là đường cao hạ xuống tâm $H$ của đáy. Trên hình biểu diễn (vẽ $\triangle ABC$ là tam giác thường trên giấy), ta xác định vị trí biểu diễn của tâm $H$ như thế nào?

**Lời giải.**
- Trong tam giác đều $ABC$, tâm đường tròn ngoại tiếp $H$ trùng với **trọng tâm $G$** của $\triangle ABC$.
- Qua phép chiếu song song (cách vẽ hình biểu diễn trên giấy), $\triangle ABC$ được vẽ thành một tam giác thường, nhưng **trọng tâm luôn được bảo toàn**.
- Do đó để vẽ $H$: ta chỉ cần lấy trung điểm $M$ của cạnh $BC$, nối $AM$ rồi chia đoạn $AM$ theo tỉ lệ $AH = \dfrac{2}{3}AM$ để chấm điểm $H$! (Không dùng thước đo góc vuông để vẽ đường cao trong hình biểu diễn!)
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hình chiếu của hai đường thẳng chéo nhau).** Cho hai đường thẳng chéo nhau $a$ và $b$. Hình chiếu song song của $a$ và $b$ lên mặt phẳng $(P)$ theo phương $l$ có thể cắt nhau được không?

**Lời giải.**
- **Có thể cắt nhau!** Nếu chọn phương chiếu $l$ không song song với mặt phẳng chứa $a$ và song song $b$, hai hình chiếu $a'$ và $b'$ nằm trong cùng mặt phẳng $(P)$ hoàn toàn có thể cắt nhau tại một điểm $I'$ (tương ứng với tia chiếu qua $I'$ song song với $l$ cắt đồng thời cả $a$ và $b$).
- Điều này giải thích vì sao khi vẽ hai cạnh chéo nhau của tứ diện trên mặt giấy phẳng, hai nét vẽ thường giao nhau dù trong không gian chúng không hề cắt nhau!
</div>

## Ứng dụng

- **Bản vẽ kĩ thuật và hình chiếu trục đo (Axonometric Projection):** Trong phần mềm thiết kế cơ khí (AutoCAD, SolidWorks), chế độ xem *Isometric* (hình chiếu trục đo đều) chính là một phép chiếu song song đặc biệt giúp kĩ sư đọc được cả ba chiều dài–rộng–cao trên một màn hình phẳng mà vẫn giữ nguyên tỉ số kích thước dọc theo mỗi trục!
- **Đồ họa 3D và đổ bóng thời gian thực (Directional Shadow Mapping):** Trong các trò chơi điện tử, ánh sáng mặt trời được mô phỏng như một nguồn sáng vô cực phát ra các tia song song; máy tính chiếu toàn bộ vật thể 3D xuống mặt đất bằng phép chiếu song song để tạo bóng đổ sắc nét.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa phép chiếu song song hình bình hành ABCD lên (P)]({{ site.baseurl }}/public/images/chapter48/ex_48_05_parallel_projection.svg)

Cho hình bình hành $ABCD$ có tâm $O$ (giao điểm hai đường chéo) không song song với phương chiếu $l$. Qua phép chiếu song song lên $(P)$, ảnh của $A, B, C, D, O$ lần lượt là $A', B', C', D', O'$. Biết $A'B' = 8\text{ cm}$ và $B'C' = 5\text{ cm}$. Tính chu vi tứ giác $A'B'C'D'$ và tỉ số $\dfrac{O'A'}{O'C'}$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì phép chiếu song song bảo toàn tính song song nên $A'B' \parallel C'D'$ và $B'C' \parallel A'D'$. Do đó $A'B'C'D'$ là **hình bình hành**.
- Chu vi $A'B'C'D'$ là $2(A'B' + B'C') = 2(8 + 5) = 26\text{ cm}$.
- Vì $O$ là trung điểm $AC$ nên $O'$ là trung điểm $A'C'$, suy ra $\dfrac{O'A'}{O'C'} = 1$.

</details>

### Bậc 2: Hiểu khái niệm

Một hình vuông $ABCD$ được đặt trong không gian sao cho mặt phẳng $(ABCD)$ **song song** với phương chiếu $l$ (nhưng các cạnh không song song $l$). Hỏi hình chiếu song song của hình vuông $ABCD$ lên mặt phẳng $(P)$ là hình gì?

<details markdown="1">
<summary>Đáp án</summary>

Là **một đoạn thẳng**! Vì toàn bộ mặt phẳng $(ABCD)$ chứa tia song song với $l$ nên khi chiếu xuống $(P)$, mọi điểm của hình vuông đều rơi dọc theo giao tuyến của $(ABCD)$ với $(P)$, tạo thành một đoạn thẳng duy nhất.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa chiếu lăng trụ tam giác theo phương cạnh bên AA']({{ site.baseurl }}/public/images/chapter48/ex_48_05_prism_proj.svg)

Cho hình lăng trụ tam giác $ABC.A'B'C'$. Xét phép chiếu song song lên mặt phẳng đáy $(ABC)$ theo phương chiếu là đường thẳng $AA'$. Chứng minh rằng hình chiếu của trọng tâm $G'$ của tam giác đáy trên $\triangle A'B'C'$ chính là trọng tâm $G$ của tam giác đáy dưới $\triangle ABC$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong hình lăng trụ $ABC.A'B'C'$, các cạnh bên $AA', BB', CC'$ song song và bằng nhau.
- Do đó theo phương chiếu $l = AA'$, hình chiếu song song lên mặt phẳng $(ABC)$ của các đỉnh $A', B', C'$ lần lượt là $A, B, C$.
- Vì phép chiếu song song bảo toàn trung điểm và tỉ số đoạn thẳng trên cùng đường thẳng, nên trung tuyến $A'M'$ của $\triangle A'B'C'$ chiếu thành trung tuyến $AM$ của $\triangle ABC$, và điểm $G'$ chia $A'M'$ theo tỉ số $\dfrac{A'G'}{A'M'} = \dfrac{2}{3}$ chiếu thành điểm chia $AM$ theo tỉ số $\dfrac{2}{3}$ — chính là trọng tâm $G$ của $\triangle ABC$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **hình ảnh nhìn bằng mắt người (hoặc máy ảnh)** với **hình chiếu song song**: tại sao khi bạn đứng giữa đường ray tàu hoả nhìn ra xa, hai thanh ray song song lại có vẻ **chụm lại tại một điểm ở chân trời**, trong khi hình chiếu song song luôn vẽ hai đường song song giữ nguyên độ song song?

<details markdown="1">
<summary>Đáp án</summary>

- **Mắt người và máy ảnh** hoạt động theo **phép chiếu xuyên tâm** (các tia sáng đi từ vật thể hội tụ về đúng $1$ điểm đặt tại mắt/ống kính). Trong phép chiếu xuyên tâm, hai đường thẳng song song không song song với mặt phẳng ảnh sẽ hội tụ tại một **điểm tụ** trên đường chân trời.
- **Phép chiếu song song** sử dụng các tia chiếu song song nhau (tương đương mắt đặt ở khoảng cách vô cực), nên **bảo toàn tính song song** và tỉ số cùng phương — cực kì thuận tiện cho bản vẽ kĩ thuật và hình học không gian phổ thông.

</details>

### Bậc 5: Khám phá mở rộng

Vẽ một đường tròn tâm $O$ nằm trong mặt phẳng không vuông góc và không song song với mặt phẳng chiếu $(P)$ thì hình chiếu song song của nó là một hình elip. Hãy suy nghĩ: hai đường kính **vuông góc** của đường tròn ban đầu có nhất thiết chiếu thành hai trục đối xứng vuông góc (trục lớn và trục nhỏ) của hình elip không? Nếu không, chúng biến thành cặp đoạn thẳng có tính chất gì đặc biệt trong hình elip?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Qua phép chiếu song song, hình chiếu của một hình vuông có thể là hình gì? Có nhất thiết là hình vuông không?

<details markdown="1">
<summary>Đáp án</summary>

Có thể là **hình bình hành** (hoặc hình chữ nhật, hình thoi, hình vuông; đặc biệt nếu mặt phẳng hình vuông song song phương chiếu thì biến thành một đoạn thẳng). Không nhất thiết là hình vuông vì phép chiếu song song không bảo toàn góc vuông và độ dài các cạnh không song song!

</details>

**Bài tập 2 (Thông hiểu).** Cho đoạn thẳng $AB$ và $M$ là điểm chia $AB$ theo tỉ số $\dfrac{AM}{MB} = \dfrac{1}{2}$ (không song song phương chiếu). Qua phép chiếu song song được ảnh $A'B'$ và $M'$. Tính $\dfrac{A'M'}{M'B'}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì phép chiếu song song bảo toàn tỉ số độ dài các đoạn trên cùng đường thẳng nên $\dfrac{A'M'}{M'B'} = \dfrac{1}{2}$.

</details>

**Bài tập 3 (Vận dụng).** Hình chiếu song song của tâm đường tròn ngoại tiếp tam giác bất kì có luôn là tâm đường tròn ngoại tiếp của tam giác ảnh không? Còn trọng tâm $G$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

- **Tâm đường tròn ngoại tiếp** (giao điểm các đường trung trực, phụ thuộc góc vuông) **không** luôn bảo toàn thành tâm ngoại tiếp của tam giác ảnh.
- **Trọng tâm $G$** (phụ thuộc trung điểm và tỉ số $\dfrac{2}{3}$ trên trung tuyến) **luôn bảo toàn** thành trọng tâm $G'$ của tam giác ảnh!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phép chiếu song song **bảo toàn**: tính thẳng hàng (và thứ tự), tính song song, trung điểm, trọng tâm, tỉ số hai đoạn thẳng cùng phương.
- Phép chiếu song song **không bảo toàn**: số đo góc (góc vuông), độ dài tuyệt đối và tỉ số hai đoạn không cùng phương (do đó không bảo toàn tâm ngoại tiếp hay trực tâm).
- Khi vẽ hình biểu diễn không gian: giữ nguyên tính song song và tỉ số đoạn thẳng cùng phương; hình tròn vẽ thành hình elip; nét khuất vẽ bằng nét đứt.

</div>
