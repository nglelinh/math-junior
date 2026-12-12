---
layout: thtt_article
title: "Âm nhạc dưới con mắt toán học"
slug: "05-am-nhac-duoi-con-mat-toan-hoc"
section: "Toán học và Đời sống"
author: "Phan Thanh Quang (Theo Benoit Rittaud trong Recherche số 378)"
issue: 331
month: "01"
year: 2005
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/331/05-am-nhac-duoi-con-mat-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

Một nhà nghiên cứu Áchentina là Dimián Zanette ở Viện Balseiro đề nghị một phương pháp để lượng hóa cấu trúc của một bản nhạc bắt đầu từ việc phân tích để phát hiện, tìm ra tính chất thống kê của tác phẩm.

Nói cách khác có thể chăng gán mỗi bản nhạc với một công thức toán, và qua công thức toán đó có thể biết được bản nhạc xuất phát?

Ta biết rằng một bản nhạc là kết quả tổng hợp của nhiều yếu tố:

- Về nội dung: tư tưởng, tình cảm, cảm hứng, tính dân tộc.
- Về hình thức: giai điệu, tiết tấu...

Yếu tố chủ yếu là nội dung, nghĩa là những điều rất là trừu tượng (tình yêu, lòng căm thù, tinh thần hăng hái, nỗi đau đớn...).

Không ai ngây thơ mà nghĩ rằng có thể "toán học hóa" một bản nhạc theo kiểu toán học hóa một hiện tượng vật lí!

Vấn đề đặt ra là: Phân tích theo quan điểm thống kê có thể tìm trong tập hợp nhiều tác phẩm âm nhạc của một tác giả nhất định một đặc trưng nào đó, có thể biểu hiện qua một hình thức định lượng (qua con số, hay đường nét...)

Vấn đề tương tự đã được George Kingsley Zipf thực hiện trong lĩnh vực văn học với tiểu thuyết *David Copperfield* của Charles Dickens. Năm 1935 nhà ngôn ngữ học Zipf đã thực hiện cụ thể ý tưởng đó như sau: Bằng cách sắp xếp các từ theo hàng của chúng từ trái sang phải, và biểu diễn trên một đồ thị số lần các từ trùng nhau theo số hàng. Zipf rất ngạc nhiên mà nhận thấy rằng đồ thị lập ra giống một cách lạ lùng với đồ thị của hàm số $y = \dfrac{1}{n^a}$ trong đó $n$ là số hàng và $a$ là một tham số gần với giá trị $1$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/thds-zipf-curve.svg' | relative_url }}" alt="Đồ thị hàm số luật lũy thừa của Zipf y = 1/x^a">
  <figcaption>Đồ thị minh họa luật lũy thừa của Zipf $y = \dfrac{1}{x^a}$</figcaption>
</figure>

Nói một cách khác, nếu để cho đơn giản ta lấy $a = 1$, thì đối với một từ bất kì trong cuốn *David Copperfield*, tích của số hàng và số lần lặp lại của một từ, là một hằng số.

Một biểu hiện định lượng của hiện tượng này đã được Herbert Simon (Đại học Carnegie Mellon của Pittsburgh, ở Pensylvanie) thực hiện năm 1955. Biểu hiện định lượng đó được đặt trên ý định tạo ra bối cảnh: trong một bài viết, khi mà bối cảnh đã được xác định, danh sách các từ "đắt giá" xuất hiện về sau có xu hướng lặp lại những từ đã xuất hiện và tỏ ra thích hợp với bối cảnh đó.

Một ví dụ có tính minh họa: trong bối cảnh đoạn văn nói về sự chia ly, từ "buồn" có xu hướng được lặp lại trong các đoạn sau khi nói về sự chia ly.

Nhưng đem cách làm đó trong tác phẩm văn học áp dụng vào tác phẩm âm nhạc sẽ vấp phải một khó khăn to lớn: đó là không có sự tương đương theo đúng nghĩa giữa từ trong văn học và "từ" trong âm nhạc. Trong công trình nghiên cứu của Zanette, nốt nhạc đóng vai trò đối tượng nghiên cứu. Bằng cách phân biệt đồng thời cao độ và trường độ của các nốt, khi phân tích bốn tổng phổ các tác phẩm của Schoenberg, Debussy, Mozart và Bach, Zanette thấy rằng những đường cong rất giống những đường mà "luật lũy thừa" của Zipf đã quan sát được đối với Dickens.

Cụ thể: Với hàm đặc trưng $\dfrac{1}{n^a}$:

- Bản *"Cantate BWV$_2$, prélude en ré"* của Jean Sébastien Bach có $a = 0,26$.
- *"Suite Bergamasque deuxième mouvement"* của Claude Debussy có $a = 0,42$.
- *"Sonate pour piano K545 premier mouvement"* của Wolfgang Amadeus Mozart có $a = 0,31$.
- *"Sérénade Opus 11, N°1"* của Arnold Schoenberg có $a = 0,81$.

Dù cho việc chọn nốt thay cho từ có những giới hạn thì cách tiến hành sự thống kê theo kiểu của Zanette cũng tương thích với ý tưởng của Simon về ý định tạo ra bối cảnh trong văn học. Tổng phổ của Schoenberg là tổng phổ duy nhất vô điệu tính, nó khác với ba tác phẩm kia bởi giá trị lớn của $a$. Sự khác nhau đó có thể diễn tả một điều là: khác với nhạc có điệu tính, nhạc vô điệu tính tìm cách tránh sự "tạo ra bối cảnh" quá nhanh.
