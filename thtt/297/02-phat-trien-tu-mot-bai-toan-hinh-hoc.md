---
layout: thtt_article
title: "Phát triển từ một bài toán hình học"
slug: "02-phat-trien-tu-mot-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Lê Duy Ninh (Nguyên GV trường ĐHSP Hà Nội 2)"
issue: 297
month: "03"
year: 2002
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/297/02-phat-trien-tu-mot-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong bài báo này chúng tôi muốn giới thiệu với các bạn một số kết quả khai thác từ một bài toán giúp bạn đọc hiểu được rõ quá trình tạo lập bài toán mới từ bài toán ban đầu, tìm được nguồn gốc của bài toán và bước đầu làm quen với tập dượt sáng tạo toán học. Trước hết ta hãy xét một kết quả hết sức quen thuộc.

**Bài toán 1.** *Cho tam giác $ABC$ và điểm $I$ trong tam giác đó. Các đường thẳng $AI, BI, CI$ cắt các cạnh $BC, CA, AB$ lần lượt tại $A', B', C'$. Chứng minh rằng*
$$\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'} = 1. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-02-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Tam giác ABC với điểm I bên trong">
</figure>

**Lời giải.** Gọi $S_1, S_2, S_3, S$ là diện tích các tam giác $IBC, ICA, IAB$ và $ABC$. Khi đó ta có các hệ thức về tỉ số diện tích:
$$\frac{IA'}{AA'} = \frac{h_I}{h_A} = \frac{S_1}{S}; \quad \frac{IB'}{BB'} = \frac{S_2}{S}; \quad \frac{IC'}{CC'} = \frac{S_3}{S}.$$
Vậy
$$\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'} = \frac{S_1 + S_2 + S_3}{S} = 1 \quad (\text{đpcm}).$$

Từ $(1)$ có
$$\frac{IA}{AA'} + \frac{IB}{BB'} + \frac{IC}{CC'} = 3 - \left(\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'}\right) = 2.$$
Vậy
$$\frac{IA}{AA'} + \frac{IB}{BB'} + \frac{IC}{CC'} = 2. \qquad (2)$$

## I) Các bất đẳng thức trong mặt phẳng

Vận dụng các hệ thức về tỉ số diện tích và các bất đẳng thức Côsi, Bunhiacôpxki dễ chứng minh được lần lượt các kết quả sau:
$$\frac{AA'}{IA'} + \frac{BB'}{IB'} + \frac{CC'}{IC'} \ge 9 \qquad (3)$$
$$\frac{IA}{IA'} + \frac{IB}{IB'} + \frac{IC}{IC'} \ge 6 \qquad (4)$$
$$\frac{IA'}{IA} + \frac{IB'}{IB} + \frac{IC'}{IC} \ge \frac{3}{2} \qquad (5)$$

Từ $(4)$ và $(5)$ rút ra $\dfrac{IA}{IA'}, \dfrac{IB}{IB'}, \dfrac{IC}{IC'}$ không cùng lớn hơn $2$; không cùng nhỏ hơn $2$ $(6)$.

$$\frac{AA'}{IA} + \frac{BB'}{IB} + \frac{CC'}{IC} \ge \frac{9}{2} \qquad (7)$$
$$\frac{IA}{IA'} \cdot \frac{IB}{IB'} \cdot \frac{IC}{IC'} \ge 8 \qquad (8)$$
$$\frac{AA'}{IA'} \cdot \frac{BB'}{IB'} \cdot \frac{CC'}{IC'} \ge 27 \qquad (9)$$
$$\frac{AA'}{IA} \cdot \frac{BB'}{IB} \cdot \frac{CC'}{IC} \ge \frac{27}{8} \qquad (10)$$

Ngoài các BĐT $(1)$ – $(10)$ chúng ta còn có các kết quả sau với $n$ là số nguyên dương:
$$\sqrt[n]{\frac{IA}{IA'}} + \sqrt[n]{\frac{IB}{IB'}} + \sqrt[n]{\frac{IC}{IC'}} \ge 3\sqrt[n]{2} \qquad (11)$$
$$\sqrt[n]{\frac{AA'}{IA}} + \sqrt[n]{\frac{BB'}{IB}} + \sqrt[n]{\frac{CC'}{IC}} \ge 3\sqrt[n]{\frac{3}{2}} \qquad (12)$$
$$\sqrt[n]{\frac{AA'}{IA'}} + \sqrt[n]{\frac{BB'}{IB'}} + \sqrt[n]{\frac{CC'}{IC'}} \ge 3\sqrt[n]{3} \qquad (13)$$
$$\sqrt[2n]{\frac{IA'}{AA'}} + \sqrt[2n]{\frac{IB'}{BB'}} + \sqrt[2n]{\frac{IC'}{CC'}} \le \sqrt[2n]{3} \qquad (14)$$
$$\sqrt[2n]{\frac{IA}{AA'}} + \sqrt[2n]{\frac{IB}{BB'}} + \sqrt[2n]{\frac{IC}{CC'}} \le \sqrt[2n]{6} \qquad (15)$$

Dấu đẳng thức xảy ra trong mỗi BĐT trên khi và chỉ khi $I$ là trọng tâm $\triangle ABC$. Xin hướng dẫn chứng minh một số BĐT.

- Áp dụng BĐT Côsi và BĐT $(8)$ ta có BĐT $(11)$ khi $n = 2$:
$$\sqrt{\frac{IA}{IA'}} + \sqrt{\frac{IB}{IB'}} + \sqrt{\frac{IC}{IC'}} \ge 3\sqrt[3]{\sqrt{\frac{IA}{IA'} \cdot \frac{IB}{IB'} \cdot \frac{IC}{IC'}}} \ge 3\sqrt[3]{\sqrt{8}} = 3\sqrt{2}.$$

- Từ $(1)$ và BĐT $(10)$ ta có BĐT $(12)$ khi $n = 2$:
$$\sqrt{\frac{AA'}{IA}} + \sqrt{\frac{BB'}{IB}} + \sqrt{\frac{CC'}{IC}} \ge 3\sqrt[3]{\sqrt{\left(\frac{AA'}{IA}\right)\left(\frac{BB'}{IB}\right)\left(\frac{CC'}{IC}\right)}} \ge 3\sqrt{\frac{3}{2}}.$$

- Áp dụng BĐT Bunhiacôpxki và $(1)$ ta được BĐT $(14)$ khi $n = 1$:
$$1 \cdot \sqrt{\frac{IA'}{AA'}} + 1 \cdot \sqrt{\frac{IB'}{BB'}} + 1 \cdot \sqrt{\frac{IC'}{CC'}} \le \sqrt{(1^2 + 1^2 + 1^2)\left(\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'}\right)} = \sqrt{3}.$$

Mời các bạn chứng minh tiếp các BĐT còn lại.

## II) Mở rộng sang không gian

Ta có thể mở rộng các bài toán nêu trên sang không gian bằng phương pháp tương tự. Bài toán trong không gian được chứng minh nhờ áp dụng hệ thức tỉ số thể tích giống như việc áp dụng hệ thức tỉ số diện tích trong hình học phẳng. Cách làm này góp phần rèn luyện kĩ năng chuyển hóa các tính chất hình học giữa mặt phẳng và không gian, từ đó thấy được mối liên hệ khăng khít giữa hai loại bài tập hình học này.

**Bài toán 2.** *Cho tứ diện $ABCD$ và điểm $I$ nằm trong tứ diện đó. Các đường thẳng $AI, BI, CI, DI$ cắt các mặt đối diện lần lượt tại $A', B', C', D'$. Chứng minh rằng*
$$\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'} + \frac{ID'}{DD'} = 1. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/figures/fig-297-02-tu-dien-abcd.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Tứ diện ABCD với điểm I bên trong">
</figure>

**Lời giải.** Ta có:
$$\frac{IA'}{AA'} = \frac{h_I}{h_A} = \frac{V_{IBCD}}{V_{ABCD}}, \quad \frac{IB'}{BB'} = \frac{V_{IACD}}{V_{ABCD}}, \quad \frac{IC'}{CC'} = \frac{V_{IABD}}{V_{ABCD}}, \quad \frac{ID'}{DD'} = \frac{V_{IABC}}{V_{ABCD}}.$$
Do đó:
$$\frac{IA'}{AA'} + \frac{IB'}{BB'} + \frac{IC'}{CC'} + \frac{ID'}{DD'} = \frac{V_{IBCD} + V_{IACD} + V_{IABD} + V_{IABC}}{V_{ABCD}} = 1.$$

Tương tự như ở phần I, chúng ta có các kết quả sau với $n$ là số nguyên dương:
$$\frac{IA}{AA'} + \frac{IB}{BB'} + \frac{IC}{CC'} + \frac{ID}{DD'} = 3 \qquad (2)$$
$$\frac{AA'}{IA'} + \frac{BB'}{IB'} + \frac{CC'}{IC'} + \frac{DD'}{ID'} \ge 16 \qquad (3)$$
$$\frac{IA}{IA'} + \frac{IB}{IB'} + \frac{IC}{IC'} + \frac{ID}{ID'} \ge 12 \qquad (4)$$
$$\frac{IA'}{IA} + \frac{IB'}{IB} + \frac{IC'}{IC} + \frac{ID'}{ID} \ge \frac{4}{3} \qquad (5)$$

$\dfrac{IA}{IA'}, \dfrac{IB}{IB'}, \dfrac{IC}{IC'}, \dfrac{ID}{ID'}$ không cùng lớn hơn $3$, không cùng nhỏ hơn $3$ $(6)$.

$$\frac{AA'}{IA} + \frac{BB'}{IB} + \frac{CC'}{IC} + \frac{DD'}{ID} \ge \frac{16}{3} \qquad (7)$$
$$\frac{IA}{IA'} \cdot \frac{IB}{IB'} \cdot \frac{IC}{IC'} \cdot \frac{ID}{ID'} \ge 81 \qquad (8)$$
$$\frac{AA'}{IA'} \cdot \frac{BB'}{IB'} \cdot \frac{CC'}{IC'} \cdot \frac{DD'}{ID'} \ge 256 \qquad (9)$$
$$\frac{AA'}{IA} \cdot \frac{BB'}{IB} \cdot \frac{CC'}{IC} \cdot \frac{DD'}{ID} \ge \frac{256}{81} \qquad (10)$$
$$\sqrt[n]{\frac{IA}{IA'}} + \sqrt[n]{\frac{IB}{IB'}} + \sqrt[n]{\frac{IC}{IC'}} + \sqrt[n]{\frac{ID}{ID'}} \ge 4\sqrt[n]{3} \qquad (11)$$
$$\sqrt[n]{\frac{AA'}{IA}} + \sqrt[n]{\frac{BB'}{IB}} + \sqrt[n]{\frac{CC'}{IC}} + \sqrt[n]{\frac{DD'}{ID}} \ge 4\sqrt[n]{\frac{4}{3}} \qquad (12)$$
$$\sqrt[n]{\frac{AA'}{IA'}} + \sqrt[n]{\frac{BB'}{IB'}} + \sqrt[n]{\frac{CC'}{IC'}} + \sqrt[n]{\frac{DD'}{ID'}} \ge 4\sqrt[n]{4} \qquad (13)$$
$$\sqrt[2n]{\frac{IA'}{AA'}} + \sqrt[2n]{\frac{IB'}{BB'}} + \sqrt[2n]{\frac{IC'}{CC'}} + \sqrt[2n]{\frac{ID'}{DD'}} \le \sqrt[2n]{4^{2n-1}} \qquad (14)$$
$$\sqrt[2n]{\frac{IA}{AA'}} + \sqrt[2n]{\frac{IB}{BB'}} + \sqrt[2n]{\frac{IC}{CC'}} + \sqrt[2n]{\frac{ID}{DD'}} \le \sqrt[2n]{3 \cdot 4^{2n-1}} \qquad (15)$$

Xin mời các bạn tự chứng minh các bất đẳng thức $(1)$ – $(15)$. Rất mong các bạn tìm được các kết quả tương tự giữa hình học phẳng và hình học không gian từ các bài toán khác.

*LTS: Tòa soạn nhận được một số kết quả tương tự, cùng nội dung với bài báo này của bạn Nguyễn Hữu Hậu, K38D, khoa Toán, ĐH Vinh. Mong nhận được các bài báo khác của bạn.*
