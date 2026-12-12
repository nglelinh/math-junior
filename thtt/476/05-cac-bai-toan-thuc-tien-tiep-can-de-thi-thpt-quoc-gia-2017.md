---
layout: thtt_article
title: "Các bài toán thực tiễn tiếp cận đề thi THPT Quốc gia 2017"
slug: 05-cac-bai-toan-thuc-tien-tiep-can-de-thi-thpt-quoc-gia-2017
section: "Chuẩn bị cho kỳ thi THPT Quốc Gia"
author: "Nguyễn Ngọc Duyệt · Phạm Bình Nguyên (GV THPT Kon Tum, Kon Tum)"
issue: 476
month: "02"
year: 2017
magazine_pages: "11–15, 27"
pages: "11–15, 27"
lang: vi
permalink: /thtt/476/05-cac-bai-toan-thuc-tien-tiep-can-de-thi-thpt-quoc-gia-2017/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Chuyển đổi môn Toán THPT Quốc gia sang hình thức trắc nghiệm đặt trọng tâm lớn hơn vào các bài toán mô hình hóa thực tiễn. Dưới đây là 10 bài toán thực tiễn có lời giải chi tiết cùng 10 bài tập trắc nghiệm luyện tập.

## Bài toán 1

Người ta muốn xây một nhà kho hình chữ nhật có diện tích mặt sàn $648\text{ m}^2$ và chiều cao cố định, ngăn thành $3$ phòng hình chữ nhật kích thước giống hệt nhau. Giá mỗi mét tường là $600\,000$ đồng. Cần xây mỗi phòng theo kích thước nào để chi phí thấp nhất?

**A.** $12 \times 18$ \quad **B.** $9 \times 24$ \quad **C.** $8 \times 27$ \quad **D.** $3 \times 72$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b1.svg' | relative_url }}" alt="Ba phương án chia 3 phòng nhà kho">
  <figcaption>Ba phương án chia nhà kho (Hình 1, Hình 2, Hình 3)</figcaption>
</figure>

**Lời giải.**
- *Trường hợp 1 (Hình 1):* Gọi chiều rộng và chiều dài mỗi phòng là $x, y > 0$. Ta có $3xy = 648 \Leftrightarrow y = \dfrac{216}{x}$. Tổng chiều dài tường:
  $$l = 6x + 4y = 6x + \frac{864}{x} = f(x) \quad (x > 0).$$
  Ta có $f'(x) = 6 - \dfrac{864}{x^2} = 0 \Rightarrow x = 12$. Lập bảng biến thiên thấy $\min f(x) = f(12) = 144\text{ m}$ khi $x = 12\text{ m}$, $y = 18\text{ m}$.
- *Trường hợp 2 (Hình 2):* Tương tự trường hợp 1, tổng chiều dài tường nhỏ nhất bằng $144\text{ m}$.
- *Trường hợp 3 (Hình 3):* Một phòng đặt dọc và hai phòng đặt ngang ($y = 2x$), tổng chiều dài tường bằng $84\sqrt{3}\text{ m} > 144\text{ m}$.

Vậy chọn **A** (kích thước mỗi phòng $12 \times 18$).

## Bài toán 2

Thầy $A$ có một tờ giấy hình tròn bán kính $12$, cắt thành một hình quạt có góc ở tâm $120^\circ$ và phần hình quạt còn lại ($240^\circ$), rồi cuộn thành hai hình nón. Tỉ số thể tích khối nón nhỏ so với khối nón lớn bằng bao nhiêu?

**A.** $\dfrac{1}{8}$ \quad **B.** $\dfrac{1}{4}$ \quad **C.** $\dfrac{\sqrt{10}}{10}$ \quad **D.** $\dfrac{\sqrt{10}}{5}$

**Lời giải.** Diện tích hình tròn $S = \pi \cdot 12^2 = 144\pi$, suy ra $S_1 = \frac{1}{3}S = 48\pi$ và $S_2 = \frac{2}{3}S = 96\pi$. Đường sinh hai hình nón đều bằng $l = 12$:
- $\pi r_1 l = 48\pi \Rightarrow r_1 = 4$, $h_1 = \sqrt{12^2 - 4^2} = \sqrt{128}$.
- $\pi r_2 l = 96\pi \Rightarrow r_2 = 8$, $h_2 = \sqrt{12^2 - 8^2} = \sqrt{80}$.

Suy ra tỉ số thể tích:

$$\frac{V_1}{V_2} = \frac{\frac{1}{3}\pi r_1^2 h_1}{\frac{1}{3}\pi r_2^2 h_2} = \frac{4^2\sqrt{128}}{8^2\sqrt{80}} = \frac{\sqrt{10}}{10}.$$

Chọn **C**.

## Bài toán 3

Cho tam giác $OAB$ vuông tại $O$ có $OA = OB = 4$. Lấy điểm $M$ trên cạnh $AB$, gọi $H$ là hình chiếu của $M$ trên $OA$. Thể tích lớn nhất của khối tròn xoay khi quay $\triangle OMH$ quanh trục $OA$ là bao nhiêu?

**A.** $\dfrac{256}{81}\pi$ \quad **B.** $\dfrac{81}{256}\pi$ \quad **C.** $\dfrac{128}{81}\pi$ \quad **D.** $\dfrac{8}{3}\pi$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b3.svg' | relative_url }}" alt="Tam giác OAB quay quanh OA">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

**Lời giải.** Đặt $OH = x$ ($0 \le x \le 4$) thì $AH = HM = 4 - x$. Thể tích khối nón tạo thành:

$$V(x) = \frac{1}{3}\pi (4 - x)^2 x = \frac{1}{3}\pi (x^3 - 8x^2 + 16x).$$

Ta có $V'(x) = \dfrac{1}{3}\pi(3x^2 - 16x + 16) = 0 \Leftrightarrow x = \dfrac{4}{3}$ hoặc $x = 4$. Từ bảng biến thiên trên $[0; 4]$, $\max V = V\!\left(\dfrac{4}{3}\right) = \dfrac{256\pi}{81}$. Chọn **A**.

## Bài toán 4

Một hình hộp chữ nhật kích thước $4 \times 4 \times h$ chứa $1$ khối cầu lớn bán kính $2$ và $8$ khối cầu nhỏ bán kính $1$ ($4$ quả ở tầng dưới và $4$ quả ở tầng trên), các khối cầu tiếp xúc nhau và tiếp xúc với các mặt hộp. Tính thể tích khối hộp.

**A.** $32 + 32\sqrt{5}$ \quad **B.** $48 + 32\sqrt{5}$ \quad **C.** $32 + 64\sqrt{2}$ \quad **D.** $32 + 32\sqrt{7}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b4.svg' | relative_url }}" alt="Mặt cắt các khối cầu trong hình hộp chữ nhật">
  <figcaption>Mặt cắt ngang 4 cầu nhỏ và mặt cắt đứng qua $A, C, O$</figcaption>
</figure>

**Lời giải.** Tâm $A, B, C, D$ của $4$ cầu nhỏ một tầng lập thành hình vuông cạnh $2$, tâm $H = AC \cap BD$ nên $AH = \sqrt{2}$. Tâm $O$ của cầu lớn thỏa $AO = 2 + 1 = 3$, suy ra $OH = \sqrt{AO^2 - AH^2} = \sqrt{7}$. Khoảng cách từ $O$ đến mỗi đáy là $\sqrt{7} + 1$, nên $h = 2(\sqrt{7} + 1) = 2 + 2\sqrt{7}$.

Thể tích khối hộp: $V = 4 \cdot 4 \cdot (2 + 2\sqrt{7}) = 32 + 32\sqrt{7}$. Chọn **D**.

## Bài toán 5

Một ngọn hải đăng tại $A$ cách bờ biển $AB = 5\text{ km}$. Trên bờ có kho hàng $C$ cách $B$ một khoảng $7\text{ km}$. Người canh hải đăng chèo đò từ $A$ đến điểm $M$ trên bờ với vận tốc $4\text{ km/h}$ rồi đi bộ đến $C$ với vận tốc $6\text{ km/h}$. Hỏi $M$ cách $B$ bao nhiêu để tổng thời gian ngắn nhất?

**A.** $0\text{ km}$ \quad **B.** $7\text{ km}$ \quad **C.** $2\sqrt{5}\text{ km}$ \quad **D.** $\dfrac{14 + 5\sqrt{5}}{12}\text{ km}$

**Lời giải.** Đặt $BM = x\text{ km}$ ($0 \le x \le 7$), suy ra $MC = 7 - x$ và $AM = \sqrt{25 + x^2}$. Tổng thời gian:

$$f(x) = \frac{\sqrt{25 + x^2}}{4} + \frac{7 - x}{6}, \qquad f'(x) = \frac{x}{4\sqrt{25 + x^2}} - \frac{1}{6}.$$

Giải $f'(x) = 0 \Rightarrow x = 2\sqrt{5} \in (0; 7)$. Từ bảng biến thiên, thời gian ngắn nhất đạt tại $x = 2\sqrt{5}\text{ km}$. Chọn **C**.

## Bài toán 6

Một phễu hình chóp tứ giác đều $S.ABCD$ đổ nước (đỉnh $S$ ở dưới) có chiều cao mực nước $2\sqrt[3]{98}\text{ cm}$. Khi đậy nắp và lật úp (đáy $ABCD$ ở dưới), chiều cao mực nước là $4\text{ cm}$. Tính chiều cao của phễu.

**A.** $12\text{ cm}$ \quad **B.** $10\text{ cm}$ \quad **C.** $14\text{ cm}$ \quad **D.** $16\text{ cm}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b6.svg' | relative_url }}" alt="Phễu hình chóp tứ giác đều khi đặt ngửa và lật úp">
  <figcaption>Hình vẽ Bài toán 6</figcaption>
</figure>

**Lời giải.** Gọi mặt nước lúc đầu là $A'B'C'D'$, lúc lật úp là $MNPQ$, $SO = x$ là chiều cao phễu, $SO' = 2\sqrt[3]{98}$ và $OH = 4 \Rightarrow SH = x - 4$. Do thể tích nước không đổi:

$$V_{S.A'B'C'D'} = V_{S.ABCD} - V_{S.MNPQ} \Leftrightarrow \left(\frac{SO'}{SO}\right)^3 = 1 - \left(\frac{SH}{SO}\right)^3 \Leftrightarrow SO'^3 = SO^3 - (SO - OH)^3.$$

Thay số: $(2\sqrt[3]{98})^3 = x^3 - (x - 4)^3 \Leftrightarrow 784 = 12x^2 - 48x + 64 \Leftrightarrow x^2 - 4x - 60 = 0 \Rightarrow x = 10\text{ cm}$. Chọn **B**.

## Bài toán 7

Sinh viên $A$ vay $20$ triệu đồng lãi suất $12\%/\text{năm}$ (bắt đầu tính lãi sau khi tốt nghiệp) và trả đều mỗi tháng $m$ triệu đồng trong $36$ tháng ($3$ năm) để hết cả gốc lẫn lãi (tính lãi ghép theo năm). Tìm $m$.

**A.** $m = \dfrac{1{,}12^3 \times 20 \times 0{,}12}{(1{,}12^3 - 1) \times 12}$ triệu \quad **B.** $m = \dfrac{1{,}12^2 \times 20 \times 0{,}12}{(1{,}12^2 - 1) \times 12}$ triệu  
**C.** $m = \dfrac{1{,}12^3 \times 36 \times 0{,}12}{(1{,}12^3 - 1) \times 12}$ triệu \quad **D.** $m = \dfrac{1{,}12^2 \times 36 \times 0{,}12}{(1{,}12^2 - 1) \times 12}$ triệu

**Lời giải.** Sau mỗi năm, dư nợ chịu lãi $12\%$ và giảm đi $12m$. Cuối năm thứ $3$ hết nợ:

$$20(1{,}12)^3 - 12m\left[1 + 1{,}12 + (1{,}12)^2\right] = 0 \Leftrightarrow 12m\cdot\frac{(1{,}12)^3 - 1}{0{,}12} = 20(1{,}12)^3$$

$$\Leftrightarrow m = \frac{20\cdot(1{,}12)^3\cdot 0{,}12}{\left[(1{,}12)^3 - 1\right]\cdot 12} \text{ triệu đồng}.$$

Chọn **A**.

## Bài toán 8

Một ao nuôi cá tra gồm hình chóp cụt chữ nhật $ABCD.EFGH$ (đáy trên $80\text{ m} \times 30\text{ m}$, đáy dưới $78\text{ m} \times 28\text{ m}$, sâu $1{,}5\text{ m}$) ghép với chóp ngược $I.EFGH$ (tổng độ sâu từ mặt ao tới $I$ là $1{,}8\text{ m}$). Cứ $10$ ngày thay $\frac{1}{2}$ lượng nước. Hỏi lượng nước mỗi lần thay gần nhất với giá trị nào?

**A.** $1827\text{ m}^3$ \quad **B.** $1890\text{ m}^3$ \quad **C.** $1773\text{ m}^3$ \quad **D.** $1882\text{ m}^3$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b8.svg' | relative_url }}" alt="Ao nuôi cá tra gồm chóp cụt và chóp ngược">
  <figcaption>Mô hình ao nuôi cá tra (Bài toán 8)</figcaption>
</figure>

**Lời giải.** Thể tích chóp cụt:

$$V = \frac{1{,}5}{3}\left(30\cdot 80 + \sqrt{30\cdot 80\cdot 28\cdot 78} + 28\cdot 78\right) \approx 3436{,}727\text{ m}^3.$$

Thể tích chóp $I.EFGH$ với chiều cao $h' = 1{,}8 - 1{,}5 = 0{,}3\text{ m}$:

$$V' = \frac{1}{3}\cdot 28\cdot 78\cdot 0{,}3 = 218{,}4\text{ m}^3.$$

Tổng thể tích $V_1 = V + V' \approx 3655{,}127\text{ m}^3$. Lượng nước mỗi lần thay: $\frac{1}{2}V_1 \approx 1827{,}5635\text{ m}^3$. Chọn **A**.

## Bài toán 9

Một màn hình cao $1{,}4\text{ m}$ đặt cao hơn tầm mắt $1{,}8\text{ m}$ (tính từ mép dưới). Hỏi phải đứng cách màn hình khoảng $AO$ bằng bao nhiêu để góc nhìn $\widehat{BOC}$ lớn nhất?

**A.** $AO = 2{,}4\text{ m}$ \quad **B.** $AO = 2\text{ m}$ \quad **C.** $AO = 2{,}6\text{ m}$ \quad **D.** $AO = 3\text{ m}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/476/figures/fig-05-b9.svg' | relative_url }}" alt="Góc nhìn màn hình">
  <figcaption>Hình vẽ Bài toán 9</figcaption>
</figure>

**Lời giải.** Đặt $OA = x > 0$. Ta có:

$$\tan\widehat{BOC} = \tan(\widehat{AOC} - \widehat{AOB}) = \frac{\frac{3{,}2}{x} - \frac{1{,}8}{x}}{1 + \frac{3{,}2}{x}\cdot\frac{1{,}8}{x}} = \frac{1{,}4x}{x^2 + 5{,}76} = f(x).$$

Ta có $f'(x) = \dfrac{-1{,}4x^2 + 8{,}064}{(x^2 + 5{,}76)^2} = 0 \Leftrightarrow x = 2{,}4$. Từ bảng biến thiên, góc nhìn lớn nhất đạt tại $AO = 2{,}4\text{ m}$. Chọn **A**.

## Bài toán 10

Một ôtô đi từ $A$ đến $B$, cùng lúc xe đạp đi từ $B$ đến $A$. Ba phút sau khi gặp nhau, ôtô quay lại đuổi xe đạp; bắt kịp rồi lại quay về hướng $B$. Nếu sau khi gặp lần đầu $1$ phút ôtô quay lại còn xe đạp tăng vận tốc lên $\frac{15}{7}$ lần thì tổng thời gian vẫn như cũ. Tính tỉ số vận tốc ôtô và xe đạp.

**A.** $2$ \quad **B.** $3$ \quad **C.** $4$ \quad **D.** $5$

**Lời giải.** Gọi vận tốc ôtô là $x$, xe đạp là $y$ ($\text{km/phút}$, $x > \frac{15}{7}y$). Thời gian chênh lệch chỉ nằm ở giai đoạn từ lúc gặp lần $1$ đến khi ôtô quay lại đúng chỗ gặp lần $1$:
- Trường hợp 1: $3 + 3 + \dfrac{6y}{x - y} + \dfrac{6y}{x - y} = 6 + \dfrac{12y}{x - y}$ phút.
- Trường hợp 2: $1 + 1 + \dfrac{2\cdot\frac{15}{7}y}{x - \frac{15}{7}y} + \dfrac{2\cdot\frac{15}{7}y}{x - \frac{15}{7}y} = 2 + \dfrac{60y}{7x - 15y}$ phút.

Cho hai thời gian bằng nhau: $6 + \dfrac{12y}{x - y} = 2 + \dfrac{60y}{7x - 15y} \Leftrightarrow 7x^2 - 16xy - 15y^2 = 0$. Đặt $t = \dfrac{x}{y} > 0$, giải $7t^2 - 16t - 15 = 0$ được $t = 3$. Chọn **B**.

## Bài tập

1. Một tấm nhôm hình chữ nhật $ABCD$ có $AD = 60\text{ cm}$ được gập theo $MN, PQ$ sao cho $AB$ trùng $DC$ tạo thành lăng trụ khuyết $2$ đáy ($AN = PD = x$). Tìm $x$ để thể tích lăng trụ lớn nhất.  
   **A.** $x = 20$ \quad **B.** $x = 30$ \quad **C.** $x = 45$ \quad **D.** $x = 40$

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/476/figures/fig-05-bt1.svg' | relative_url }}" alt="Gập tấm nhôm thành lăng trụ tam giác">
     <figcaption>Hình vẽ Bài tập 1</figcaption>
   </figure>

2. Xây bồn nước hình hộp chữ nhật trong góc phòng tắm (chỉ xây $2$ vách dày $1\text{ dm}$), kích thước phủ bì dài $5\text{ m}$, rộng $1\text{ m}$, cao $2\text{ m}$, gạch kích thước $20\text{ cm} \times 10\text{ cm} \times 5\text{ cm}$ (bỏ qua vữa). Hỏi cần ít nhất bao nhiêu viên gạch và thể tích thực của bồn là bao nhiêu lít?  
   **A.** $1180$ viên, $8820$ lít \quad **B.** $1180$ viên, $8800$ lít \quad **C.** $1182$ viên, $8820$ lít \quad **D.** $1182$ viên, $8800$ lít

3. Một hồ hình chữ nhật rộng $50\text{ m}$, dài $200\text{ m}$. Vận động viên chạy dọc bờ đoạn $x$ với vận tốc $4{,}5\text{ m/s}$ rồi bơi chéo tới góc đối diện với vận tốc $1{,}5\text{ m/s}$. Cần chạy bao xa để đến đích nhanh nhất?  
   **A.** $x \approx 182{,}3\text{ m}$ \quad **B.** $x \approx 152{,}3\text{ m}$ \quad **C.** $x \approx 183{,}3\text{ m}$ \quad **D.** $x \approx 197{,}5\text{ m}$

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/476/figures/fig-05-bt3.svg' | relative_url }}" alt="Chạy và bơi qua hồ chữ nhật">
     <figcaption>Hình vẽ Bài tập 3</figcaption>
   </figure>

4. Một bể tắm nước nóng gồm hình trụ trên (đường kính $2{,}6\text{ m}$, sâu $4{,}5\text{ dm}$) đồng tâm với hình trụ dưới (đường kính $2\text{ m}$, sâu $4{,}0\text{ dm}$), mực nước thấp hơn miệng bể $1\text{ dm}$. Tính lượng nước trong bể.  
   **A.** $3115$ lít \quad **B.** $3646$ lít \quad **C.** $2801$ lít \quad **D.** $1161$ lít

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/476/figures/fig-05-bt4.svg' | relative_url }}" alt="Bể tắm nước nóng hai tầng hình trụ">
     <figcaption>Hình vẽ Bài tập 4</figcaption>
   </figure>

5. Một công ty có $50$ căn hộ cho thuê. Nếu giá thuê $2\,000\,000$ đồng/tháng thì kín phòng; cứ tăng giá thêm $100\,000$ đồng/tháng lại có thêm $2$ căn hộ bỏ trống. Giá thuê nào cho doanh thu cao nhất?  
   **A.** $2\,200\,000$ \quad **B.** $2\,150\,000$ \quad **C.** $2\,250\,000$ \quad **D.** $2\,300\,000$

6. Một cái ly hình nón thể tích $48\pi\text{ cm}^3$ đang chứa nước có chiều cao bằng $\dfrac{1}{\sqrt[3]{4}}$ chiều cao ly. Thả viên bi hình cầu vào ngập hoàn toàn thì nước dâng vừa đầy ly. Tính bán kính viên bi.  
   **A.** $6\text{ cm}$ \quad **B.** $\sqrt[3]{18}\text{ cm}$ \quad **C.** $4\text{ cm}$ \quad **D.** $3\text{ cm}$

7. Thầy $A$ vay ngân hàng $300$ triệu đồng lãi suất $6\%/\text{năm}$ và trả đều mỗi tháng trong $5$ năm để hết nợ. Hỏi mỗi tháng cần trả bao nhiêu (làm tròn đến nghìn đồng)?  
   **A.** $5\,935\,000$ \quad **B.** $5\,550\,000$ \quad **C.** $6\,200\,000$ \quad **D.** $5\,320\,000$

8. Mắc dây điện từ nhà máy $A$ trên bờ đến đảo $C$ ($CB \perp AB$, $CB = 1\text{ km}$, $AB = 4\text{ km}$) theo đường $A \to S \to C$ ($S \in AB$). Chi phí dưới nước là $5000\text{ USD/km}$, trên cạn là $3000\text{ USD/km}$. Hỏi $S$ cách $A$ bao nhiêu để chi phí nhỏ nhất?  
   **A.** $\dfrac{15}{4}\text{ km}$ \quad **B.** $\dfrac{13}{4}\text{ km}$ \quad **C.** $\dfrac{10}{4}\text{ km}$ \quad **D.** $\dfrac{3}{4}\text{ km}$

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/476/figures/fig-05-bt8.svg' | relative_url }}" alt="Mắc dây điện từ bờ ra đảo">
     <figcaption>Hình vẽ Bài tập 8</figcaption>
   </figure>

9. Hộp sữa hình trụ có thể tích $V$ không đổi. Để diện tích toàn phần nhỏ nhất, bán kính đáy $R$ bằng bao nhiêu?  
   **A.** $R = \sqrt[3]{\dfrac{V}{2\pi}}$ \quad **B.** $R = \sqrt[3]{\dfrac{V}{\pi}}$ \quad **C.** $R = \sqrt{\dfrac{V}{2\pi}}$ \quad **D.** $R = \sqrt{\dfrac{V}{\pi}}$

10. Một cốc giấy hình nón có thể tích $27\text{ cm}^3$, chiều cao $h$ và bán kính đáy $r$. Tìm $r$ để diện tích xung quanh (lượng giấy) nhỏ nhất.  
   **A.** $r = \sqrt[4]{\dfrac{3^6}{2\pi^2}}$ \quad **B.** $r = \sqrt[6]{\dfrac{3^8}{2\pi^2}}$ \quad **C.** $r = \sqrt[4]{\dfrac{3^8}{2\pi^2}}$ \quad **D.** $r = \sqrt[6]{\dfrac{3^6}{2\pi^2}}$
