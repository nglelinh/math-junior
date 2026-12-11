---
layout: thtt_article
title: "Một bài toán khá thú vị – Một phản thí dụ bất ngờ"
slug: "10-mot-bai-toan-kha-thu-vi-mot-phan-thi-du-bat-ngo"
section: "Chuyên đề toán học"
author: "Nguyễn Văn Ban (TP. Hồ Chí Minh)"
issue: 253
month: "07"
year: 1998
magazine_pages: "21–22"
pages: "21–22"
lang: vi
permalink: /thtt/253/10-mot-bai-toan-kha-thu-vi-mot-phan-thi-du-bat-ngo/
---

Tôi bắt gặp bài toán sau đây:

> *Cho một tam giác $ABC$. Vẽ bên ngoài tam giác đó những tam giác cân $ABD, BCE, ACF$ sao cho $AD = BD = BE = CE = CF = AF$. Chứng minh rằng $AE, BF, CD$ đồng quy.*

Tôi ngỡ rằng đây là trường hợp mở rộng bài toán quen thuộc, với điểm Torricelli, nên rất thích.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-10-h1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC và ba tam giác cân dựng bên ngoài ABD, BCE, ACF">
  <figcaption>Hình 1</figcaption>
</figure>

Nhưng chứng minh theo nhiều cách (với kiến thức Hình học 8, 9) đều không đi đến kết quả. Tôi vẽ hình nhiều lần, vẽ tương đối to và cố gắng thật chính xác, vẫn luôn thấy ba đường thẳng $AE, BF, CD$ đồng quy! Tôi tìm cách giải bằng lượng giác khá phức tạp, nhưng vẫn không kết luận được. Cuối cùng tôi thử giải bằng phương pháp tọa độ Descartes cho một trường hợp cụ thể, rất giản đơn: Cho đỉnh $B$ trùng với gốc tọa độ, cạnh $BC$ nằm trên trục hoành: $B(0; 0),\; C(3; 0)$ và $A(1; 2)$, và chọn $AD = BD = BE = CE = CF = AF = \sqrt{10}$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-10-h2.svg' | relative_url }}" alt="Hình 2: Hệ tọa độ Descartes cho phản thí dụ với B(0;0), C(3;0), A(1;2)">
  <figcaption>Hình 2</figcaption>
</figure>

Nếu chứng minh được ba đường thẳng nói trên đồng quy thì còn phải tìm cách chứng minh tổng quát. Nhưng may thay, từ thí dụ trên đây tôi đã nhận ra một kết quả bất ngờ, mà cũng khá thú vị: mình đã bị cặp mắt đánh lừa! Ba đường thẳng nói trên có đồng quy đâu! Trường hợp cụ thể nêu trên đây là một phản thí dụ bác bỏ kết luận của bài toán. Xin nêu cách giải sau đây:

Để tìm phương trình của ba đường thẳng $AE, BF, CD$ (từ đó xác định giao điểm của chúng), ta phải tìm tọa độ các điểm $E, F, D$ thuộc các đường trung trực của $BC, AC, AB$ qua các điểm $N(1{,}5;\; 0),\; P(2;\; 1),\; M(0{,}5;\; 1)$.

**1)** Do $AC$ có phương trình $y = -x + 3$ nên đường thẳng $PF$ có hệ số góc $a = 1$. Từ đó $\triangle PHF$ (h.2) là tam giác vuông cân:
$$PH = HF = PF \cdot \cos 45^\circ = PF \cdot \frac{\sqrt{2}}{2}.$$
Mà $PF^2 = FC^2 - PC^2 = 10 - 2 = 8 \Rightarrow PF = 2\sqrt{2}$, nên $PH = HF = 2\sqrt{2}\cdot\dfrac{\sqrt{2}}{2} = 2$.

Vì vậy ta có $F(4;\; 3)$ và đường thẳng $BF$ có phương trình:
$$y = \frac{3}{4} x. \tag{1}$$

**2)** Tương tự như vậy, phương trình của đường thẳng $AB$ là $y = 2x$, nên đường thẳng $MD$ có hệ số góc là $-\dfrac{1}{2}$. Từ đó, trong tam giác vuông $DKM$ (h.2), $KM = 2KD$, và:
$$KD^2 + KM^2 = 5KD^2 = MD^2.$$
Mà $MD^2 = AD^2 - AM^2 = (\sqrt{10})^2 - \left(\dfrac{\sqrt{5}}{2}\right)^2 = 8{,}75$.

Vậy $KD^2 = \dfrac{8{,}75}{5} \Rightarrow KD = \sqrt{1{,}75} = \dfrac{\sqrt{7}}{2}$.

Từ đó ta có:
$$D\left(\frac{1 - 2\sqrt{7}}{2};\; \frac{2 + \sqrt{7}}{2}\right).$$

Và phương trình đường thẳng $CD$ là:
$$y = -\frac{4 - \sqrt{7}}{3} x + 4 - \sqrt{7}. \tag{2}$$

**3)** Trong tam giác $CNE$:
$$NE^2 = (\sqrt{10})^2 - (1{,}5)^2 = 7{,}75 \iff NE = \frac{\sqrt{31}}{2}.$$
Và ta có:
$$E\left(1{,}5;\; -\frac{\sqrt{31}}{2}\right).$$

Phương trình đường thẳng $AE$:
$$y = -(\sqrt{31} + 4)x + 6 + \sqrt{31}. \tag{3}$$

Từ (1) và (3), giao điểm $S$ của $BF$ và $AE$ có hoành độ được xác định bởi phương trình:
$$\frac{3}{4}x = -(\sqrt{31} + 4)x + 6 + \sqrt{31}$$
$$x = \frac{4(6 + \sqrt{31})}{4\sqrt{31} + 19} \approx 1{,}1211502\dots$$
và $S(1{,}1211502\dots;\; 0{,}8408626\dots)$.

Từ (1) và (2), giao điểm $T$ của $BF$ và $CD$ có hoành độ được xác định bởi phương trình:
$$\frac{3}{4}x = -\frac{4 - \sqrt{7}}{3}x + 4 - \sqrt{7}$$
$$x = \frac{4(8 - \sqrt{7})}{19} \approx 1{,}1272102\dots$$
và $T(1{,}1272102\dots;\; 0{,}8454076\dots)$.

**Vậy là $S \ne T$, và ba đường thẳng $AE, BF, CD$ không đồng quy!**

Vậy là ta đã kết luận được rồi, không cần phải tìm giao điểm $R$ của $AE$ và $CD$. Song, nếu tìm tọa độ của $R$ thì ta sẽ thấy rằng $R, S, T$ rất... rất gần nhau, gần đến mức mắt thường không thể nào phân biệt được! Quả vậy, từ (2) và (3), ta có:
$$-(\sqrt{31} + 4)x + 6 + \sqrt{31} = -\frac{4 - \sqrt{7}}{3}x + 4 - \sqrt{7}$$
$$x \approx 1{,}1203513\dots$$
và $R(1{,}1203513\dots;\; 0{,}848507\dots)$.

Vậy là tọa độ của $R, S, T$ chỉ sai khác nhau ở chữ số phần nghìn của đơn vị đo. Mà đơn vị đo ta chọn thường không đủ lớn để ta nhận thấy sự khác biệt đó; do đó ta luôn thấy ba đường thẳng $AE, BF, CD$ đồng quy! Một bài học bổ ích về cảnh giác với thị giác!

Đề nghị bạn đọc tìm giúp một cách giải khác (bằng phản chứng), bác bỏ kết luận nêu ra trong bài toán trên đây.
