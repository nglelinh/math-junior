---
layout: thtt_article
title: "Một bài toán hình học hay và những vấn đề liên quan"
slug: "05-mot-bai-toan-hinh-hoc-hay-va-nhung-van-de-lien-quan"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 558
month: 12
year: 2023
magazine_pages: "17–22"
pages: "17–22"
lang: vi
permalink: /thtt/558/mot-bai-toan-hinh-hoc-hay-va-nhung-van-de-lien-quan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

## I. ĐẶT BÀI TOÁN

Xét bài toán phẳng tổng quát sau: *"Cho trước tam giác có diện tích bằng $1$. Gọi $k$ là số tự nhiên có tính chất là trong $k$ điểm được đặt bên trong tam giác luôn có $3$ điểm là đỉnh của tam giác có diện tích không vượt quá $\dfrac{1}{4}$. Hãy xác định số $k$ nhỏ nhất có thể ($k_{\min}$)?"* (Quy ước không có ba điểm nào thẳng hàng).

**Bài toán 1.** *Cho $9$ điểm trong một tam giác có diện tích $1$, chứng minh rằng có ba điểm trong số $9$ điểm đó tạo thành một tam giác có diện tích lớn nhất là $\dfrac{1}{4}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-1.svg' | relative_url }}" alt="Hình 1: Chia tam giác thành 4 tam giác bằng nhau">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Các đường trung bình phân chia tam giác đã cho thành $4$ tam giác bằng nhau có diện tích $\dfrac{1}{4}$ (Hình 1). Vì $9 = 2 \times 4 + 1$ nên theo nguyên lý Dirichlet, có ít nhất một trong $4$ tam giác chứa ít nhất $3$ điểm đã cho (đpcm).

**Bài toán 2.** *Cho $7$ điểm trong một tam giác có diện tích bằng $1$, chứng minh rằng ba điểm trong số đó tạo thành một tam giác có diện tích lớn nhất là $\dfrac{1}{4}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-2.svg' | relative_url }}" alt="Hình 2: Chia tam giác thành 2 tam giác và 1 hình bình hành">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** Vì $7 = 2 \times 3 + 1$, chỉ cần dựng hai đường trung bình chia tam giác thành $3$ chuồng chim: $2$ tam giác diện tích $\dfrac{1}{4}$ và $1$ hình bình hành diện tích $\dfrac{1}{2}$ (Hình 2). Có ít nhất một phần chứa ít nhất $3$ điểm. Nếu $3$ điểm nằm trong hình bình hành diện tích $\dfrac{1}{2}$ thì tam giác tạo bởi chúng có diện tích không vượt quá $\dfrac{1}{4}$.

Ta thấy $k$ không thể bằng $4$ (đặt $3$ điểm ở $3$ đỉnh và $1$ điểm ở trọng tâm thì mọi tam giác có diện tích $\dfrac{1}{3}$ hoặc $1$). Do đó $k_{\min} = 5$:

**Bài toán 3 (Bài toán 5 điểm — Alexander Soifer, 1987).** *Cho $5$ điểm trong tam giác có diện tích $1$, chứng minh rằng có ba điểm trong số đó tạo thành tam giác có diện tích lớn nhất bằng $\dfrac{1}{4}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-3.svg' | relative_url }}" alt="Hình 3: Chia tam giác bằng 3 đường trung bình">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh** *(Của Royce Peng).* Các đường trung bình phân chia tam giác thành $4$ phần bằng nhau (Hình 3). Ít nhất một phần chứa ít nhất $2$ điểm $V_1, V_2$. Nếu tam giác ở giữa $MNK$ chứa $V_1, V_2$ thì một tam giác góc (giả sử $\triangle MBN$) chứa thêm một điểm $V_3$, khi đó $V_1, V_2, V_3$ nằm trong hình bình hành $MBNK$ diện tích $\dfrac{1}{2}$ nên $S_{V_1V_2V_3} \le \dfrac{1}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-4.svg' | relative_url }}" alt="Hình 4: Dải giữa hai đường thẳng l1, l2 song song với V1V2">
  <figcaption>Hình 4</figcaption>
</figure>

Nếu một tam giác góc (giả sử $\triangle AMK$) chứa $V_1, V_2$ (Hình 4), quỹ tích các điểm $X$ sao cho $S_{V_1XV_2} = \dfrac{1}{4}$ là hai đường thẳng $l_1, l_2$ song song $V_1V_2$. Vì $A, M, N, K$ đều nằm trong hình bình hành $AMNK$ diện tích $\dfrac{1}{2}$ nên chúng đều nằm trong (hoặc trên) dải giới hạn bởi $l_1, l_2$. Chỉ một mảnh $\mathbf{P}$ của $\triangle MBN$ (hoặc $\triangle NCK$) nằm ngoài dải. Nếu có điểm $V_3$ nằm trong dải thì $S_{V_1V_2V_3} \le \dfrac{1}{4}$; ngược lại cả $3$ điểm $V_3, V_4, V_5$ nằm trong mảnh $\mathbf{P}$ của $\triangle MBN$ nên $S_{V_3V_4V_5} \le S_{MBN} = \dfrac{1}{4}$. Vậy $k_{\min} = 5$.

## II. LÀM CHẶT THÊM KẾT QUẢ BÀI TOÁN

**Định lý Kahle (2008).** *Bất kỳ $5$ điểm nào trong tam giác có diện tích $1$ cũng chứa $3$ điểm tạo thành tam giác có diện tích nhiều nhất là $\dfrac{6}{25}$.*

**Bài toán Mở.** *Tìm $\alpha$ nhỏ nhất sao cho $5$ điểm bất kỳ trong tam giác có diện tích $1$ luôn chứa ba điểm tạo thành tam giác có diện tích lớn nhất là $\alpha$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-5.svg' | relative_url }}" alt="Hình 5: Cấu hình 5 điểm của Kahle">
  <figcaption>Hình 5</figcaption>
</figure>

Với cấu hình $5$ điểm ở Hình 5 ($B, E$ là trung điểm hai cạnh bên; $C, D$ chia đáy thành ba phần bằng nhau), mọi tam giác đều có diện tích $\ge \dfrac{1}{6}$, từ đó Kahle phỏng đoán $\alpha = \dfrac{1}{6}$ (Hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-6.svg' | relative_url }}" alt="Hình 6: Phỏng đoán của Kahle alpha = 1/6">
  <figcaption>Hình 6. Phỏng đoán của Kahle $\alpha = \frac{1}{6}$</figcaption>
</figure>

Tuy nhiên, hai nhà toán học Pháp *Francesco De Comité* và *Jean-Paul Delahaye* (ĐH Lille) đã tìm ra phản ví dụ (Hình 7) cho thấy $\alpha \ge 3 - 2\sqrt{2} \approx 0{,}17157287\dots$, đồng thời chứng minh được $\alpha \le \dfrac{121}{625} = 0{,}1936$ và nêu phỏng đoán mới $\alpha = 3 - 2\sqrt{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-7.svg' | relative_url }}" alt="Hình 7: Phỏng đoán mới alpha = 3 - 2 căn 2">
  <figcaption>Hình 7. Một phỏng đoán mới cho $N = 5$: $\alpha = 3 - 2\sqrt{2}$</figcaption>
</figure>

## III. MỞ RỘNG RA KHÔNG GIAN

Xét bài toán không gian $(*)$: *"Cho trước tứ diện $ABCD$ có thể tích bằng $V$. Gọi $k$ là số tự nhiên có tính chất là trong $k$ điểm đặt bên trong tứ diện (không có $4$ điểm đồng phẳng) luôn có $4$ điểm tạo thành tứ diện có thể tích không vượt quá $\dfrac{V}{8}$. Hãy xác định $k_{\min}$?"*

**Bài toán 1'.** *Cho $25$ điểm trong một tứ diện $ABCD$ có thể tích $V$, chứng minh có bốn điểm tạo thành tứ diện có thể tích lớn nhất là $\dfrac{V}{8}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-8.svg' | relative_url }}" alt="Hình 8: Chia tứ diện ABCD thành 8 phần thể tích V/8 bằng 7 mặt phẳng song song">
  <figcaption>Hình 8</figcaption>
</figure>

**Chứng minh.** Trên cạnh $AB$ lấy $7$ điểm $B_i$ ($i = 1, \dots, 7$) sao cho $\dfrac{AB_i}{AB} = \dfrac{\sqrt[3]{i} }{2}$, dựng $7$ mặt phẳng qua $B_i$ song song với đáy $(BCD)$ cắt $AC, AD$ tại $C_i, D_i$ (Hình 8). Khi đó $\dfrac{V_{AB_iC_iD_i} }{V} = \left(\dfrac{\sqrt[3]{i} }{2}\right)^3 = \dfrac{i}{8}$, nên $7$ mặt phẳng chia tứ diện thành $8$ phần có thể tích bằng nhau bằng $\dfrac{V}{8}$. Với $25 = 3 \times 8 + 1$ điểm, theo nguyên lý Dirichlet có ít nhất một phần chứa ít nhất $4$ điểm.

**Bài toán 2'.** *Cho $16$ điểm trong một tứ diện $ABCD$ có thể tích $V$, chứng minh có bốn điểm tạo thành tứ diện có thể tích lớn nhất là $\dfrac{V}{8}$.*

**Chứng minh.** Vẫn dùng Hình 8, chia tứ diện thành $5$ phần: tứ diện $AB_1C_1D_1$ (thể tích $V/8$), hình chóp cụt $B_7C_7D_7.BCD$ (thể tích $V/8$), và $3$ hình chóp cụt $B_iC_iD_i.B_{i+2}C_{i+2}D_{i+2}$ ($i = 1, 3, 5$) có thể tích $V/4$. Thể tích lớn nhất $V_i$ của tứ diện nội tiếp trong hình chóp cụt thứ $i$ là:
$$\frac{V_i}{V} = \left(\frac{\sqrt[3]{i + 2} }{2} - \frac{\sqrt[3]{i} }{2}\right)\left(\frac{\sqrt[3]{i + 2} }{2}\right)^2 = \frac{i + 2 - \sqrt[3]{i(i + 2)^2} }{8} < \frac{1}{8} \qquad (\forall i = 1, 3, 5).$$
Theo nguyên lý Dirichlet với $16 = 3 \times 5 + 1$ điểm, luôn có một phần chứa ít nhất $4$ điểm, tạo thành tứ diện có thể tích $\le \dfrac{V}{8}$.

**Bổ đề (chặn dưới $k_{\min} > 5$).** *Các đoạn nối các đỉnh của tứ diện với trọng tâm các mặt đối diện cắt nhau tại trọng tâm $R$ của tứ diện và bị $R$ chia theo tỉ lệ $3 : 1$ tính từ đỉnh.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-05-9.svg' | relative_url }}" alt="Hình 9: Trọng tâm R của tứ diện ABCD">
  <figcaption>Hình 9</figcaption>
</figure>

Do $RO : DO = 1 : 4$ nên bốn tứ diện $RABC, RABD, RACD, RBCD$ đều có thể tích $\dfrac{V}{4} > \dfrac{V}{8}$. Chọn $5$ điểm gồm $4$ đỉnh và trọng tâm $R$, không có $4$ điểm nào tạo thành tứ diện có thể tích $\le \dfrac{V}{8}$. Vậy $5 < k_{\min} \le 16$ — và giá trị chính xác của $k_{\min}$ trong không gian vẫn là một bài toán mở!

### Tài liệu tham khảo
- [1] Matthew Kahle. *Points in a triangle forcing small triangles*. arXiv:0811.2449v1.
- [2] F. De Comité & J.-P. Delahaye, *Triangles* (LIFL).
- [3] Понарин Я. П. *Треугольники и тетраэдры*.
- [4] Alexander Soifer. *How Does One Cut A Triangle*.
