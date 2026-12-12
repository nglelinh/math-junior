---
layout: thtt_article
title: "Dùng tính chất tiếp tuyến ba đường cônic để giải toán"
slug: "07-dung-tinh-chat-tiep-tuyen-ba-duong-conic-de-giai-toan"
section: "Phương pháp giải toán"
author: "Phan Cung Đức (GV khối PTCTT, ĐHKHTN – ĐHQG Hà Nội)"
issue: 343
month: "01"
year: 2006
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/343/07-dung-tinh-chat-tiep-tuyen-ba-duong-conic-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/photos/banner-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Ba đường cong Elip $(E): \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$, Hyperbol $(H): \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ và Parabol $(P): y^2 = 2px$ thường được gọi chung là ba đường cônic vì đó là ba nghiệm hình thu được khi cắt mặt nón tròn xoay (cone) bằng một mặt phẳng. Ở bài này, chúng tôi sử dụng các khái niệm, các kí hiệu, các phương trình (PT) dạng chính tắc... của chúng đã được xây dựng trong sách giáo khoa (SGK).

Khi giải một bài toán có liên quan đến tiếp tuyến của ba đường cônic, học sinh thường có thói quen sử dụng "Phương pháp giải tích", nghĩa là xuất phát từ PT của tiếp tuyến, viết PT các đường có liên quan, tìm tọa độ của một điểm bằng cách giải hệ PT hai đường đi qua điểm đó, tìm quỹ tích của điểm chuyển động bằng cách tìm PT của đường quỹ tích... Đây là một phương pháp cơ bản, dễ trình bày nhưng thường nặng về tính toán và rất dễ bị nhầm lẫn. Do đó, chúng tôi muốn trao đổi thêm một phương pháp khác, đó là "Phương pháp hình học". Chúng ta sẽ khai thác các tính chất hình học của tiếp tuyến để có lời giải thuần túy hình học, trình bày gọn gàng hơn và ít tính toán hơn. Vì thế, sẽ tiết kiệm được thời gian khi làm bài và nhất là trong phòng thi.

Cơ sở lí luận của phương pháp này là định lí đã được trình bày trong các bộ SGK cũ, chẳng hạn cuốn Hình học 12 (GS. Văn Như Cương chủ biên).

**Định lí.** *Cho điểm $M$ tùy ý thuộc đường cônic $(C)$. Gọi $(t)$ là tiếp tuyến qua $M$ đối với $(C)$. Khi đó:*
1) *Nếu $(C)$ là $(E)$ thì $(t)$ là phân giác ngoài của góc $F_1MF_2$.*
2) *Nếu $(C)$ là $(H)$ thì $(t)$ là phân giác trong của góc $F_1MF_2$.*
3) *Nếu $(C)$ là $(P)$ thì $(t)$ là phân giác trong của góc $FMH$ ($H$ là hình chiếu vuông góc của $M$ lên đường chuẩn $(d)$).*

Các kết quả sau nhận được trực tiếp từ định lí trên. Có thể chứng minh các kết quả này bằng phương pháp giải tích. Các bạn hãy thử xem.

**Kết quả 1** *(Nếu $(C)$ là $(E)$ hoặc $(H)$).* *Gọi $E_1, E_2$ theo thứ tự là các điểm đối xứng của $F_1, F_2$ qua $(t)$ thì $E_1, M, F_2$ (hoặc $E_2, M, F_1$) thẳng hàng và $F_1E_2 = F_2E_1 = 2a$ (xem h. 1 và h. 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tiếp tuyến của elip (E) và các điểm đối xứng E1, E2">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tiếp tuyến của hyperbol (H) và các điểm đối xứng E1, E2">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đó nếu cho $M$ chuyển động trên $(C)$ thì quỹ tích của $E_1$ là đường tròn tâm $F_2$ bán kính $2a$ (kí hiệu $(F_2; 2a)$) và của $E_2$ là đường tròn $(F_1; 2a)$. Ngoài ra, nếu gọi $H_1, H_2$ theo thứ tự là hình chiếu vuông góc của $F_1, F_2$ lên $(t)$ thì quỹ tích của $H_1$ và $H_2$ là đường tròn $(O; a)$.

**Kết quả 2** *(Nếu $(C)$ là $(P)$).* *Gọi $H$ là điểm đối xứng của $F$ qua $(t)$ thì $H$ thuộc đường chuẩn $(d)$. Gọi $K$ là hình chiếu vuông góc của $F$ lên $(t)$ thì $K$ thuộc trục tung (h. 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tiếp tuyến của parabol (P)">
  <figcaption>Hình 3</figcaption>
</figure>

Bây giờ chúng ta đưa một vài thí dụ minh họa.

### Thí dụ 1

*Giả sử $M$ là điểm thuộc $(E): \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ và $(t)$ là tiếp tuyến qua $M$ đối với $(E)$. Đường thẳng $(d)$ qua $O$, vuông góc với $(t)$ cắt $MF_1, MF_2$ lần lượt ở $M_1, M_2$. Tìm quỹ tích của các điểm $M_1$ và $M_2$ khi $M$ thay đổi trên $(E)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-4.svg' | relative_url }}" alt="Hình 4 — Minh họa Thí dụ 1 với elip (E)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải** *(h. 4).* Vì khi $M$ thay đổi trên $(E)$, $(d) \perp (t)$ nên $d \parallel F_1E_1$ dẫn đến $M_2$ là trung điểm của $E_1F_2$ nên $F_2M_2 = \dfrac{1}{2} F_2E_1 = a$. Vậy quỹ tích của $M_2$ là đường tròn $(F_2; a)$.

Tương tự, quỹ tích của $M_1$ là đường tròn $(F_1; a)$.  
*(Các bạn tự làm phần đảo).*

### Thí dụ 2

*Cho điểm $M$ tùy ý thuộc $(H): \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ và $(t)$ là tiếp tuyến của $(H)$ qua $M$. $(t)$ cắt trục tung ở $N$. Gọi $N_1, N_2$ là hình chiếu vuông góc của $N$ lên $MF_1, MF_2$. Chứng minh đường thẳng $(N_1N_2)$ đi qua một điểm cố định khi $M$ thay đổi trên $(H)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-5.svg' | relative_url }}" alt="Hình 5 — Minh họa Thí dụ 2 với hyperbol (H)">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải** *(h. 5).* Đường thẳng qua $F_1$ song song với $MF_2$ cắt $N_1N_2$ tại $E$. Từ định lí trên ta thấy $\triangle MN_1N_2$ cân tại $M$ suy ra $\triangle EF_1N_1$ cân tại $F_1 \Rightarrow F_1E = F_1N_1$ mà $\triangle NN_1F_1 = \triangle NN_2F_2 \Rightarrow F_1N_1 = F_2N_2$. Vậy $F_1E = F_2N_2$, dẫn đến tứ giác $F_1EF_2N_2$ là hình bình hành. Do đó hai đường chéo của nó cắt nhau tại trung điểm của mỗi đường. Vậy $N_1N_2$ luôn qua điểm $O$ cố định (đpcm).

### Thí dụ 3

*Cho parabol $(P): y^2 = 2px$. Hãy dựng đường tròn $(O_1)$ vừa tiếp xúc với tia $Ox$ tại tiêu điểm $F$ vừa tiếp xúc với $(P)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/343/figures/conic-hinh-6.svg' | relative_url }}" alt="Hình 6 — Minh họa Thí dụ 3 với parabol (P) và đường tròn (O1)">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải** *(h. 6).* Giả sử đường tròn $(O_1)$ tiếp xúc với $(P)$ tại $M$. Tiếp tuyến chung $(t)$ của $(P)$ và đường tròn $(O_1)$ qua $M$ cắt trục hoành ở $N$. Do $(t)$ là phân giác trong của $\widehat{HMF}$ nên $\widehat{NMF} = \widehat{FNM}$. Mặt khác $NM = NF$ nên $\triangle NMF$ đều, suy ra $\widehat{MFN} = 60^\circ$.

Vậy điểm $M$ là giao điểm của $(P)$ với đường thẳng cố định đi qua $F$, lập với tia $FO$ một góc $60^\circ$. Từ đó tâm $O_1$ xác định và suy ra cách dựng đường tròn $(O_1)$. Bài toán có hai nghiệm hình đối xứng nhau qua $Ox$.

Các bạn hãy giải lại các thí dụ trên bằng phương pháp giải tích để có sự so sánh giữa hai phương pháp.
