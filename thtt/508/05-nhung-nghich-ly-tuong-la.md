---
layout: thtt_article
title: "Những nghịch lý tưởng là..."
issue: 508
section: "Lịch sử Toán học"
author: "Nguyễn Thủy Thanh"
pages: "17-20, 31"
permalink: /thtt/508/nhung-nghich-ly-tuong-la/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học" />
</figure>

Trong tiến trình phát triển của toán học, các *nghịch lý* (tiếng Hy Lạp cổ: *aporia* – "tình thế không lối thoát") nhiều lần làm rung chuyển nền tảng tư duy logic, đồng thời thúc đẩy những bước tiến sâu sắc trong Giải tích và Lý thuyết tập hợp.

## I. Nghịch lý Zenon

Zenon xứ Elea (khoảng 490–430 tr. CN), nhà triết học Hy Lạp cổ đại, đã nêu ra hàng loạt nghịch lý nổi tiếng nhằm đặt câu hỏi về bản chất của chuyển động, không gian và thời gian liên tục. Như nhóm nhà toán học N. Bourbaki từng nhận xét, các lập luận của Zenon chạm đúng vào vấn đề vô hạn và giới hạn mà mãi nhiều thế kỷ sau Giải tích hiện đại mới lý giải thấu đáo.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/photos/portrait-zenon.webp' | relative_url }}" alt="Chân dung Zenon xứ Elea (490-430 tr. CN)" />
  <figcaption>Zenon xứ Elea (490–430 tr. CN).</figcaption>
</figure>

### 1. Nghịch lý "Phép lưỡng phân" (Dichotomy)

Để đi hết một quãng đường có độ dài $1$, người đi bộ trước hết phải đi qua nửa quãng đường $\frac{1}{2}$, sau đó đi tiếp nửa phần còn lại $\frac{1}{4}$, rồi $\frac{1}{8}$, cứ thế mãi. Vì có vô hạn chặng đường cần vượt qua, Zenon lập luận rằng chuyển động không thể nào kết thúc (thậm chí không thể bắt đầu).

Với công cụ chuỗi số vô hạn của Giải tích hiện đại, tổng vô hạn các đoạn đường ngắn dần này hội tụ về đúng độ dài toàn quãng đường:
$$\sum_{n=1}^{\infty} \frac{1}{2^n} = \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = 1.$$
Nhà toán học Hermann Weyl còn nêu một minh họa nổi tiếng về chiếc máy tính thực hiện phép tính đầu tiên trong $\frac{1}{2}$ phút, phép thứ hai trong $\frac{1}{4}$ phút, phép thứ ba trong $\frac{1}{8}$ phút… Về mặt toán học, tổng thời gian chỉ là $1$ phút dù số bước là vô hạn.

### 2. Nghịch lý "Achilles và Rùa"

Achilles chạy nhanh hơn Rùa nhiều lần, nhưng nếu Rùa xuất phát trước một khoảng cách $\Delta_0$, thì khi Achilles chạy hết $\Delta_0$ trong thời gian $t_0 = \frac{\Delta_0}{v_A}$, Rùa đã kịp tiến thêm một đoạn $\Delta_1 = v_R t_0 = \frac{v_R}{v_A}\Delta_0$. Khi Achilles chạy hết $\Delta_1$, Rùa lại tiến thêm $\Delta_2 = \left(\frac{v_R}{v_A}\right)^2\Delta_0$, và quá trình cứ lặp lại vô hạn lần. Do đó dường như Achilles không bao giờ đuổi kịp Rùa.

Thực chất, gọi $m = \frac{v_A}{v_R} > 1$ là tỉ số vận tốc, tổng thời gian cho vô hạn chặng rượt đuổi đó là một cấp số nhân lùi vô hạn hội tụ:
$$T = \sum_{n=0}^{\infty} \frac{\Delta_0}{v_A}\left(\frac{v_R}{v_A}\right)^n = \frac{\Delta_0}{v_A - v_R} < +\infty.$$
Tương tự, quãng đường Achilles và Rùa đi được đến lúc gặp nhau là:
$$S_A = \Delta_0 + \frac{\Delta_0}{m} + \frac{\Delta_0}{m^2} + \dots = \frac{m\Delta_0}{m - 1}, \qquad S_R = \frac{\Delta_0}{m} + \frac{\Delta_0}{m^2} + \dots = \frac{\Delta_0}{m - 1}.$$
Nhìn từ góc độ tập hợp vô hạn (liên hệ với nghịch lý Galilei dạng $1 + \lambda = \lambda$ với bản số vô hạn $\lambda$), việc chia một khoảng thời gian hữu hạn thành vô hạn khoảng con không hề làm thời gian đó trở thành vô hạn.

## II. Một số nghịch lý trong Lý thuyết tập hợp

Từ thời cổ đại, Eubulides (thế kỷ IV tr. CN) đã nêu ra nghịch lý *"Người nói dối"* (*"Câu tôi đang nói là sai"*): nếu câu đó đúng thì nội dung của nó lại khẳng định nó sai, còn nếu nó sai thì hóa ra người nói đã nói thật. Đến cuối thế kỷ XIX – đầu thế kỷ XX, khi Georg Cantor xây dựng Lý thuyết tập hợp (LTTH) ngây thơ, những nghịch lý tự quy chiếu tương tự đã xuất hiện ngay trong lòng toán học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/photos/portrait-cantor-russell.webp' | relative_url }}" alt="Chân dung Georg Cantor và Bertrand Russell" />
  <figcaption>Georg Cantor (1845–1918) và Bertrand Russell (1872–1970).</figcaption>
</figure>

### 1. Nghịch lý Cantor (1899)

Xét tập hợp $\mathscr{C}$ gồm *tất cả mọi tập hợp*. Gọi $\mathscr{M}_{\mathscr{C}}$ là tập tất cả các tập con của $\mathscr{C}$. Theo định lý Cantor về bản số tập lũy thừa, ta luôn có:
$$\operatorname{card}(\mathscr{M}_{\mathscr{C}}) > \operatorname{card}(\mathscr{C}).$$
Mặt khác, vì mỗi phần tử của $\mathscr{M}_{\mathscr{C}}$ là một tập hợp nên đều thuộc $\mathscr{C}$, tức $\mathscr{M}_{\mathscr{C}} \subseteq \mathscr{C}$, kéo theo:
$$\operatorname{card}(\mathscr{M}_{\mathscr{C}}) \le \operatorname{card}(\mathscr{C}).$$
Hai bất đẳng thức này mâu thuẫn nhau trực tiếp.

### 2. Nghịch lý Russell (1902–1903)

Năm 1902, Bertrand Russell chia mọi tập hợp thành hai loại: *tập bất thường* (tự chứa chính nó làm phần tử, $X \in X$) và *tập thông thường* (không chứa chính nó, $X \notin X$). Xét tập hợp $\mathscr{N}$ gồm tất cả các tập thông thường:
$$\mathscr{N} = \{X \mid X \notin X\}.$$
Câu hỏi đặt ra là: $\mathscr{N}$ có thuộc chính nó hay không?
- Nếu $\mathscr{N} \in \mathscr{N}$ thì theo định nghĩa của $\mathscr{N}$, nó phải thỏa mãn $\mathscr{N} \notin \mathscr{N}$ (mâu thuẫn).
- Nếu $\mathscr{N} \notin \mathscr{N}$ thì $\mathscr{N}$ là tập thông thường, nên theo định nghĩa lại phải có $\mathscr{N} \in \mathscr{N}$ (mâu thuẫn).

Để minh họa sinh động nghịch lý này cho công chúng, năm 1918 Russell kể câu chuyện *"Người thợ cạo râu"* (phiên bản trong quân đội):

Một người lính nhận lệnh của chỉ huy: phải cạo râu cho *tất cả mọi binh lính không tự cạo được* trong đơn vị và *nghiêm cấm* cạo râu cho những người tự cạo được. Anh lính liền hỏi lại chỉ huy: *"Thế ai sẽ cạo râu cho tôi?"*
- Nếu anh tự cạo cho mình, anh thuộc nhóm "tự cạo lấy", nên bị cấm tự cạo.
- Nếu anh không tự cạo cho mình, anh thuộc nhóm "không tự cạo được", nên theo lệnh anh lại phải cạo cho chính mình.

Cho đến nay, trong Lý thuyết tập hợp đã phát hiện gần hai mươi nghịch lý gắn liền với cách định nghĩa quá tự do khái niệm tập hợp. Để tránh mâu thuẫn, toán học hiện đại xây dựng các hệ tiên đề chặt chẽ (như ZFC), loại bỏ các đối tượng "quá lớn" như "tập hợp tất cả các tập hợp" hay "tập hợp tất cả các tập hợp không tự chứa mình". Nhờ đó, di sản Lý thuyết tập hợp của G. Cantor vẫn đứng vững như đá tảng của toán học hiện đại.

---

### Math Jokes

**Theorem.** *All numbers are equal zero.*

**Proof.** Suppose $a = b$. Then $a = b$, so $a^2 = ab$. By subtracting $b^2$ from the last equality we get $a^2 - b^2 = ab - b^2$, hence $(a - b)(a + b) = b(a - b)$, thus $a + b = b$, therefore finally $a = 0$.
