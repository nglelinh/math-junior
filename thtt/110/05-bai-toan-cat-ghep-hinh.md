---
layout: thtt_article
title: "Bài toán cắt ghép hình"
slug: "05-bai-toan-cat-ghep-hinh"
section: "Bạn có biết?"
category: "Bạn có biết?"
author: "H.C."
issue: 110
month: 5
year: 1979
magazine_pages: "12–14"
pages: "Tr. 12–14"
lang: vi
permalink: /thtt/110/05-bai-toan-cat-ghep-hinh/
prev_url: /thtt/110/04-de-ra-ky-nay-110/
next_url: /thtt/110/06-thi-vo-dich-quoc-te-lan-thu-21/
---

**1.** Bài toán đặt ra như sau: *Cho hai hình đa giác có diện tích bằng nhau (tương đương); hãy cắt đa giác này ra một số (hữu hạn) mảnh rồi ghép các mảnh này lại để được đa giác kia. Nếu làm được như vậy thì ta nói rằng hình đa giác này đã được cắt ghép thành hình đa giác kia (hay là: hai hình đa giác đó là đẳng hợp).*

Thí dụ: hình 1 cho thấy hình tam giác đều có thể cắt ra thành $4$ mảnh và ghép lại để được một hình vuông. Hình 2 cho thấy một hình sao $6$ cánh có thể cắt ghép thành một hình vuông và hình 3 cho thấy một hình đa giác đều $12$ cạnh có thể cắt ghép thành một hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Cắt tam giác đều thành 4 mảnh ghép lại thành hình vuông">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Cắt ghép hình sao 6 cánh thành hình vuông">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Cắt ghép hình đa giác đều 12 cạnh thành hình vuông">
  <figcaption>Hình 3</figcaption>
</figure>

**2.** Cuối thế kỷ trước, người ta đã chứng minh được rằng bài toán trên đây *bao giờ cũng giải được*, nghĩa là mọi hình đa giác có thể cắt ghép thành một hình đa giác bất kỳ khác, tương đương với nó, nghĩa là: *hai hình đa giác tương đương thì đẳng hợp*. Cách chứng minh định lý này dựa vào hai điều sau đây:

a) Có thể cắt mọi hình đa giác ra thành một số hữu hạn hình tam giác;

b) Mọi hình tam giác có thể cắt ghép thành một hình chữ nhật có cạnh dài bằng $a$ cho trước.

Như vậy, mọi hình đa giác có thể cắt ghép thành một hình chữ nhật có một cạnh bằng $a$ cho trước, sau khi thực hiện ba động tác sau đây:

- Cắt đa giác cho trước ra thành các hình tam giác;
- Cắt ghép mỗi hình tam giác thành một hình chữ nhật có một cạnh bằng $a$;
- Cuối cùng, ghép các hình chữ nhật có một cạnh bằng nhau (bằng $a$) để được một hình chữ nhật lớn có một cạnh bằng $a$.

Thực hiện ba động tác trên đây theo thứ tự ngược lại, ta có thể cắt ghép hình chữ nhật lớn này thành một hình đa giác cho trước, tương đương với đa giác ban đầu.

**3.** Phương pháp trên đây bảo đảm để bất kỳ đa giác nào cũng có thể cắt ghép thành một đa giác khác tương đương với nó. Tuy nhiên, theo phương pháp này thì số mảnh được cắt ra có thể rất lớn. Vấn đề được đặt ra là: tìm cách cắt ghép để trong mỗi trường hợp, số mảnh được cắt ra là *ít nhất*. Đây là một bài toán khó và chưa có lời giải.

Người ta đã tìm thấy rằng: có thể cắt hình tam giác thành $4$ mảnh để ghép thành hình vuông, thành $6$ mảnh để ghép thành hình ngũ giác, thành $5$ mảnh để ghép thành hình lục giác; có thể cắt hình vuông thành $6$ mảnh để ghép thành hình ngũ giác (hình 4); v.v... như trong bảng sau đây:

| | Tam giác | Hình vuông | Ngũ giác | Lục giác |
| :--- | :---: | :---: | :---: | :---: |
| **Hình vuông** | 4 | | 6 | 5 |
| **Ngũ giác** | 6 | 6 | | 5 |
| **Lục giác** | 5 | 5 | 11 | |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Cắt hình vuông thành 6 mảnh ghép thành hình ngũ giác đều">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h5.svg' | relative_url }}" alt="Hình 5: Cắt hình bát giác đều thành 5 mảnh ghép thành hình vuông ABCD">
  <figcaption>Hình 5</figcaption>
</figure>

Hình 5 cho thấy rõ một hình bát giác đều có thể cắt ra thành $5$ mảnh để ghép thành một hình vuông ($ABCD$). Các bạn thử tìm tòi xem có thể rút các con số trong bảng trên đây xuống nhỏ hơn nữa không?

**4.** Một vấn đề tương tự là: *hãy cắt một số hình đa giác cho trước để ghép lại thành một hình đa giác cho trước.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h6.svg' | relative_url }}" alt="Hình 6: Cắt 3 hình vuông ghép thành 1 hình vuông gồm 9 mảnh">
  <figcaption>Hình 6</figcaption>
</figure>

Hình 6 cho thấy một cách cắt ba hình vuông để ghép thành một hình vuông: giữ nguyên hình vuông $1$, cắt mỗi hình vuông $2$ và $3$ thành hai mảnh theo một đường chéo; ghép bốn mảnh này quanh hình vuông $1$, sau đó cắt theo các đường $AA', BB', CC', DD'$ rồi ghép lại để được hình vuông $ABCD$. Theo cách cắt ghép này (do một nhà thiên văn học nêu ra ở thế kỷ thứ X), hình vuông mới được ghép thành từ $9$ mảnh. Hình 7 cho một cách cắt ghép khác, chỉ gồm có $6$ mảnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h7.svg' | relative_url }}" alt="Hình 7: Cắt 3 hình vuông ghép thành 1 hình vuông chỉ gồm 6 mảnh">
  <figcaption>Hình 7</figcaption>
</figure>

Bằng cách cắt ghép hình, ta có một cách chứng minh hay của định lý Pi-ta-go (chứng minh rằng hình vuông dựng trên cạnh huyền của một tam giác vuông có diện tích bằng tổng các diện tích của hai hình vuông dựng trên hai cạnh của góc vuông): Giả sử $AB \ge AC$ (hình 8); từ tâm $O$ của hình vuông dựng trên $AB$, ta kẻ đường song song và đường vuông góc với cạnh huyền $BC$; cắt hình vuông này theo hai đường vừa kẻ, ta có thể ghép $4$ mảnh này với hình vuông dựng trên $AC$, và được hình vuông dựng trên $BC$ (các đường chấm chấm trên hình 8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/110/figures/fig-05-h8.svg' | relative_url }}" alt="Hình 8: Chứng minh định lý Pi-ta-go bằng phương pháp cắt ghép hình">
  <figcaption>Hình 8</figcaption>
</figure>

**5.** Một bài toán tương tự được đặt ra với hình đa diện: Có phải mọi hình đa diện có thể cắt ghép thành một hình đa diện bất kỳ tương đương với nó, nói cách khác: có phải mọi hình đa diện tương đương thì đẳng hợp không? Đó là bài toán thứ $3$ trong số $23$ bài toán nổi tiếng mà nhà toán học Đức Hin-be nêu lên năm 1900, những bài toán khó mà thế kỷ thứ 19 thách thức thế kỷ thứ 20.

Tuy nhiên bài toán này của Hin-be đã được một học trò của ông là Mac-đen giải được ngay trong năm 1901. Điều lý thú là Mac-đen đã chứng minh được rằng *có những hình đa diện tương đương nhưng không đẳng hợp*, thí dụ đơn giản nhất là: *hình lập phương không có thể cắt ghép thành một hình tứ diện đều tương đương với nó.*

*H.C.*
