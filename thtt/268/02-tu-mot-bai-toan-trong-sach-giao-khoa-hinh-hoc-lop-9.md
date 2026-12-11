---
layout: thtt_article
title: "Từ một bài toán trong sách giáo khoa Hình học lớp 9"
slug: "02-tu-mot-bai-toan-trong-sach-giao-khoa-hinh-hoc-lop-9"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (cựu SV khoa Toán, ĐHSP Vinh)"
issue: 268
month: "10"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/268/02-tu-mot-bai-toan-trong-sach-giao-khoa-hinh-hoc-lop-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong tác phẩm nổi tiếng *"Giải bài toán như thế nào?"*, Pôlia cho rằng: Ví như dòng sông nào cũng bắt nguồn từ những con suối nhỏ, mỗi bài toán dù khó đến đâu cũng có nguồn gốc từ những bài toán đơn giản, có khi rất quen thuộc đối với chúng ta. Vì vậy, trong quá trình tìm tòi lời giải các bài toán, việc tìm hiểu xuất xứ của chúng sẽ giúp chúng ta nảy sinh ra những *"ý chói lọi"* (từ của Pôlia), đôi lúc còn tìm được đúng chìa khóa để giải các bài toán đó. Đặc biệt, nếu phát hiện ra bài toán cần giải có nguồn gốc từ một bài toán trong sách giáo khoa (SGK), thì tình huống càng trở nên thú vị hơn.

Xin hãy lấy một thí dụ: Cách đây không lâu, trong một kì thi học sinh giỏi toán lớp 9 toàn quốc, có bài toán hình học khá khó như sau:

## Bài toán 1

Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$ và một điểm $M$ trên cung $BC$ không chứa $A$. Gọi $H, I, K$ lần lượt là chân đường vuông góc hạ từ $M$ đến $BC, CA, AB$. Chứng minh hệ thức:
$$\frac{1}{MH} = \frac{1}{MI} + \frac{1}{MK}.$$

Cái khó của bài toán này là các đại lượng hình học nằm ở mẫu thức, và việc chứng minh các hệ thức như vậy không quen thuộc đối với học sinh ở bậc trung học cơ sở. Tuy nhiên, bài toán này liên quan với một bài toán quen thuộc trong SGK hình học lớp 9.

## Bài toán 2

Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$ và một điểm $M$ trên cung $BC$ không chứa $A$. Chứng minh hệ thức:
$$MA = MB + MC.$$

**Lời giải.** Giải bài toán này khá đơn giản (Hình 1). Trên $MA$ lấy điểm $N$ sao cho $MN = MB$. Khi đó hai tam giác $MBC$ và $NBA$ bằng nhau nên $MC = NA$. Do đó $MB + MC = MN + NA = MA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 và Bài toán 2">
  <figcaption>Hình 1</figcaption>
</figure>

Điều thú vị ở đây là từ kết quả bài toán thứ hai, dễ dàng suy ra kết quả của bài toán thứ nhất. Thật vậy, từ sự đồng dạng của các cặp tam giác $MHC, MKA$ và $MHB, MIA$ suy ra:
$$MC = \frac{MH \cdot MA}{MK} \quad \text{và} \quad MB = \frac{MH \cdot MA}{MI}. \tag{1}$$

Thay các hệ thức này vào hệ thức $MA = MB + MC$ và rút gọn, ta được hệ thức:
$$\frac{1}{MH} = \frac{1}{MI} + \frac{1}{MK}.$$

Phân tích các bài toán trên, ta thấy giả thiết tam giác $ABC$ đều phải chăng là quá chặt? Và nảy sinh vấn đề: nếu tam giác $ABC$ tùy ý thì sẽ thu được kết quả tương tự như thế nào? Lúc đó dễ thấy các hệ thức ở $(1)$ vẫn đúng, còn hệ thức $MA = MB + MC$ không luôn luôn xảy ra, nhưng theo định lí Ptôlêmê đối với tứ giác nội tiếp $ABMC$ ta có hệ thức:
$$MA \cdot BC = MB \cdot AC + MC \cdot AB. \tag{2}$$

Thay các hệ thức ở $(1)$ vào $(2)$, ta có:
$$\frac{BC}{MH} = \frac{AC}{MI} + \frac{AB}{MK}$$
và ta thu được bài toán sau, tổng quát hơn bài toán đầu tiên.

## Bài toán 3

Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và một điểm $M$ trên cung $BC$ không chứa $A$. Gọi $H, I, K$ là chân đường vuông góc hạ từ $M$ đến $BC, CA, AB$. Chứng minh hệ thức:
$$\frac{BC}{MH} = \frac{AC}{MI} + \frac{AB}{MK}.$$

Đây là một bài toán đã được ra trong một kì thi vô địch toán ở Mỹ, và là hệ thức thứ 10 mà tôi nêu lên trong bài báo *"Tứ giác nội tiếp và ngoại tiếp đường tròn"* (THVTT, số 252, tháng 6 năm 1998). Cũng trong bài báo này, tôi đề nghị các bạn giải hộ bài toán tương tự:

> *"$ABCD$ là tứ giác nội tiếp khi và chỉ khi các chân đường vuông góc hạ từ $D$ đến $BC, CA, AB$ cùng nằm trên một đường thẳng"* (Hệ thức 6).

Rất vui vì bạn Ngô Văn Thái đã nêu ra hai cách giải khá đẹp cho bài toán này (trong bài *"Bàn tiếp về điều kiện để tứ giác nội tiếp"*, THVTT, số 258, tháng 12/1998).

Ở đây, xin nêu lên một điều kiện cần và đủ khác để một tứ giác là nội tiếp:

## Bài toán 4

Cho tứ giác $ABCD$. Gọi $H, I, K$ lần lượt là chân đường vuông góc hạ từ $D$ đến $AB, BC, CA$. Chứng minh rằng tứ giác $ABCD$ nội tiếp được trong một đường tròn khi và chỉ khi:
$$\frac{CA}{DK} = \frac{AB}{DH} + \frac{BC}{DI}.$$

**Lời giải.** Điều kiện cần được suy ra từ bài toán 3. Ta chứng minh điều kiện đủ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/268/figures/fig-02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 4">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $D'$ là giao điểm của $BD$ với đường tròn ngoại tiếp tam giác $ABC$. Khi đó tứ giác $ABCD'$ là tứ giác nội tiếp nên:
$$\frac{AB}{D'H'} + \frac{BC}{D'I'} = \frac{CA}{D'K'}, \tag{3}$$
trong đó $H', I', K'$ lần lượt là chân các đường vuông góc hạ từ $D'$ đến $AB, BC, CA$ (Hình 2).

Mặt khác:
$$\frac{D'H'}{DH} = \frac{D'B}{DB} = \frac{D'I'}{DI}$$
nên:
$$D'H' = \frac{D'B \cdot DH}{DB} \quad \text{và} \quad D'I' = \frac{D'B \cdot DI}{DB}. \tag{4}$$

Thay $(4)$ vào $(3)$, ta có:
$$\frac{AB}{DH} + \frac{BC}{DI} = \frac{CA \cdot D'B}{DB \cdot D'K'},$$
mà $\dfrac{AB}{DH} + \dfrac{BC}{DI} = \dfrac{CA}{DK}$ (gt) nên:
$$\frac{D'B}{DB} = \frac{D'K'}{DK} = \frac{D'M}{DM}$$
trong đó $M$ là giao điểm của $DB$ với $AC$. Theo tính chất tỉ lệ thức, ta có:
$$\frac{|DB - D'B|}{DB} = \frac{|DM - D'M|}{DM} \implies \frac{DD'}{DB} = \frac{DD'}{DM}$$
mà $DB > DM$ nên $DD' = 0 \implies D' \equiv D$. Do đó $ABCD$ là tứ giác nội tiếp.

Để kết thúc, tôi xin tâm sự với các bạn rằng: Việc học tập các kiến thức trong sách giáo khoa nói chung và giải các bài tập trong các sách ấy là hết sức cần thiết, vì chúng chính là những con suối nhỏ, giúp chúng ta tạo ra những con sông lớn: con sông sáng tạo trong học tập bây giờ và phát minh, nghiên cứu khoa học sau này.

Mời các bạn cùng tìm các bài tập trong sách giáo khoa toán ở bậc trung học cơ sở có liên quan bài toán sau đây và tìm lời giải của chúng.

## Bài toán 5

Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Cát tuyến quay quanh $A$ cắt hai đường tròn $(O)$ và $(O')$ tại $M$ và $N$. Tìm tập hợp các trung điểm của $MN$.
