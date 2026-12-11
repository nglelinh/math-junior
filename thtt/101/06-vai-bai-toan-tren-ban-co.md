---
layout: thtt_article
title: "Vài bài toán trên bàn cờ"
slug: "06-vai-bai-toan-tren-ban-co"
section: "Bạn đọc tìm tòi"
author: "Lê Thống Nhất"
issue: 101
month: "3–4"
year: 1978
magazine_pages: "12–14"
lang: vi
permalink: /thtt/101/06-vai-bai-toan-tren-ban-co/
---

Xin giới thiệu với các bạn một số bài toán khá thú vị trên bàn cờ Châu Âu ($8 \times 8$).

## Bài toán 1

**Đề bài.** Một bàn cờ Châu Âu bị khoét mất $2$ ô cùng màu thì không thể chia phần còn lại thành $31$ hình chữ nhật kích thước $2 \times 1$.

*Lời giải.* Nhìn lên bàn cờ Châu Âu ta thấy ngay lời giải. Thật vậy giả sử chia được phần còn lại thành $31$ hình chữ nhật kích thước $2 \times 1$, thì mỗi hình chữ nhật sẽ có $1$ ô đen và $1$ ô trắng. Như vậy suy ra với $31$ hình này ta có $31$ ô đen và $31$ ô trắng. Điều này vô lý vì sau khi bỏ đi $2$ ô cùng màu thì trên phần còn lại số ô đen và số ô trắng không thể bằng nhau.

*Chú ý:* Bài toán này nếu phát biểu không ở trên bàn cờ Châu Âu mà phát biểu như bài 1/85 thì lời giải tương tự như trên chắc là cũng khó nghĩ ra, và một câu hỏi đặt ra: «Nếu khoét đi $2$ ô khác màu thì vấn đề sẽ như thế nào?» Ta có bài toán sau.

## Bài toán 2

**Đề bài.** Một bàn cờ Châu Âu bị khoét mất $2$ ô khác màu thì chia được phần còn lại thành $31$ hình chữ nhật kích thước $2 \times 1$.

*Lời giải.* Ta dùng «mẹo» sau:

Các bạn hãy cắt bàn cờ theo những đường kẻ đậm (Hình 1). Các bạn sẽ được một băng kín mà đi theo băng này thì các ô đen, trắng là kề xen kẽ nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Bàn cờ 8x8 cắt thành một băng kín đi qua 64 ô xen kẽ đen trắng">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu bàn cờ khoét đi $2$ ô khác màu, ta có $2$ khả năng:

1. Hai ô bỏ đi là kề nhau ở trên băng, vậy khi cắt đi hai ô này ta có được một băng hở mà các ô đen trắng là kề xen kẽ nhau. Các bạn kể từ một đầu nào đó của băng mà cắt những hình chữ nhật kích thước $2 \times 1$.
2. Hai ô bỏ đi là không kề nhau ở trên băng. Khi cắt đi hai ô này ta có $2$ băng hở, do hai ô bỏ đi khác màu nên trên mỗi băng hở này thì số các ô là chẵn mà các ô đen, trắng vẫn kề xen kẽ nhau. Trên mỗi băng này các bạn lại thực hiện phép cắt những hình chữ nhật kích thước $2 \times 1$ kể từ một đầu nào đó của băng.

Chắc các bạn nghĩ ngay đến việc chia bàn cờ thành những hình khác thì thế nào? Xin các bạn theo dõi bài toán sau.

## Bài toán 3

**Đề bài.** Một bàn cờ Châu Âu có thể chia thành $21$ hình chữ nhật kích thước $3 \times 1$ và $1$ hình vuông kích thước $1 \times 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Chia bàn cờ 8x8 thành 21 hình chữ nhật 3x1 và 1 hình vuông 1x1">
  <figcaption>Hình 2</figcaption>
</figure>

*Lời giải.* Hình 2 chính là câu giải đáp. Các bạn hãy nghĩ các cách chia khác. Để các bạn đỡ mất công khi tìm cách chia khác, xin mời bạn để ý tới cái hình vuông kích thước $1 \times 1$ ở phép chia. Liệu hình vuông này có thể ở một vị trí bất kỳ trên bàn cờ được không? Bài toán 3 chắc với các bạn chưa thú vị lắm. Nhưng đây mới chỉ là bài toán «gợi vấn đề». Các bạn hãy theo dõi bài toán lý thú sau.

## Bài toán 4

**Đề bài.** Tìm những vị trí của hình vuông kích thước $1 \times 1$ của phép chia ở bài toán 3.

*Lời giải.* Ở đây ta lại sử dụng một cái «mẹo» khá là độc đáo. Các bạn hãy kẻ các đường «đậm liền» và các đường «đậm đứt» như Hình 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Các đường chéo đậm liền và đậm đứt xác định 4 vị trí hình vuông 1x1 trong bài toán 4">
  <figcaption>Hình 3</figcaption>
</figure>

Chúng ta nhận xét rằng: bất cứ hình chữ nhật kích thước $3 \times 1$ nào cũng có $1$ ô bị đường «đậm liền» cắt và $1$ ô bị đường «đậm đứt» cắt ($2$ ô này có thể chỉ là một) và không có quá $1$ ô bị đường «đậm liền» cắt, cũng như không có quá $1$ ô bị đường «đậm đứt» cắt. Như vậy mỗi hình chữ nhật kích thước $3 \times 1$ có $1$ và chỉ $1$ ô bị đường «đậm liền» cắt. Ta thấy bàn cờ có $22$ ô bị đường «đậm liền» cắt. Vậy $21$ hình chữ nhật $3 \times 1$ chỉ mới có đúng $21$ ô bị đường «đậm liền» cắt. Do đó hình vuông kích thước $1 \times 1$ còn lại phải bị đường «đậm liền» cắt (mới đủ $22$ ô bị đường «đậm liền» cắt). Lý luận tương tự đối với các ô bị đường «đậm đứt» cắt ta cũng suy ra hình vuông kích thước $1 \times 1$ còn lại phải bị đường «đậm đứt» cắt. Do vậy hình vuông kích thước $1 \times 1$ bị cả hai loại đường cắt, nên vị trí của nó chỉ có thể ở ô bị hai đường thuộc loại khác nhau cắt. Trên bàn cờ có $4$ ô như thế. Từ cách chia ở Hình 2 ta dùng các phép quay xung quanh tâm bàn cờ các góc $90^\circ, 180^\circ, 270^\circ$ ta có các cách chia ứng với các vị trí tìm được.

Tóm lại: có $4$ và chỉ $4$ vị trí mà hình vuông kích thước $1 \times 1$ có thể chiếm được.

Có bạn nghĩ đến việc chia bàn cờ thành các hình chữ nhật kích thước $4 \times 1$, việc này lời giải quá dễ dàng. Bây giờ chúng ta xét bài toán sau, bài toán này tôi đã tìm ra lời giải từ lời giải bài toán 4.

## Bài toán 5

**Đề bài.** Một bàn cờ Châu Âu có thể chia thành $12$ hình chữ nhật kích thước $5 \times 1$ và $1$ hình vuông kích thước $2 \times 2$. Chứng tỏ rằng vị trí của hình vuông này là duy nhất.

*Lời giải.* Tôi xin phép không tô đen những ô của bàn cờ vì đến lúc này bài toán không liên quan tới vấn đề đó. Ta giải quyết vấn đề: nếu chia được theo yêu cầu bài toán thì hình vuông kích thước $2 \times 2$ có thể và chỉ có thể ở đâu, từ đó ta sẽ suy ra cách chia. Ở đây tôi dùng «mẹo» bắt chước lời giải bài toán 4. Tôi kẻ các đường «đậm liền» và «đậm đứt» như Hình 4. Ta thấy một hình chữ nhật kích thước $5 \times 1$ bất kỳ có đúng $1$ ô bị đường «đậm liền» cắt. Do đó $12$ hình chữ nhật kích thước $5 \times 1$ sẽ có đúng $12$ ô bị đường «đậm liền» cắt. Mà bàn cờ có đúng $14$ ô bị đường «đậm liền» cắt, do đó hình vuông kích thước $2 \times 2$ phải có đúng $2$ ô bị đường «đậm liền» cắt. Lý luận tương tự đối với các đường «đậm đứt» ta cũng suy ra: hình vuông kích thước $2 \times 2$ phải có đúng $2$ ô bị đường «đậm đứt» cắt.

Tóm lại hình vuông kích thước $2 \times 2$ chỉ có thể ở vị trí để sao cho có đúng $2$ ô bị đường «đậm liền» cắt và có đúng $2$ ô bị đường «đậm đứt» cắt.

Như vậy chỉ có thể hình vuông này nằm đúng giữa bàn cờ.

Ta chỉ ra cách chia như trên Hình 4 (để đỡ vẽ thêm hình khác).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4: Chia bàn cờ 8x8 thành 12 hình chữ nhật 5x1 và 1 hình vuông 2x2 ở chính giữa">
  <figcaption>Hình 4</figcaption>
</figure>

Giải xong bài toán này rồi, tôi nghĩ ngay ra bài toán sau và cũng dùng cái «mẹo» trên để giải.

## Bài toán 6

**Đề bài.** Bàn cờ Châu Âu có thể chia thành $10$ hình chữ nhật kích thước $6 \times 1$ và $1$ hình vuông kích thước $2 \times 2$. Tìm tất cả các vị trí có thể được của hình vuông này.

*Lời giải.* Tôi kẻ các đường «đậm liền» và «đậm đứt» như Hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h5.svg' | relative_url }}" alt="Hình 5: Các đường chéo đậm liền và đậm đứt trong bài toán 6 (chia thành 10 hình 6x1 và 1 hình vuông 2x2)">
  <figcaption>Hình 5</figcaption>
</figure>

Giả sử chia được theo yêu cầu bài toán 6 thì bất cứ hình chữ nhật kích thước $6 \times 1$ nào cũng có đúng $1$ ô bị đường «đậm liền» cắt. Do đó $10$ hình chữ nhật kích thước $6 \times 1$ sẽ có đúng $10$ ô bị đường «đậm liền» cắt. Mà bàn cờ có $12$ ô bị đường «đậm liền» cắt, vậy hình vuông kích thước $2 \times 2$ phải có đúng $2$ ô bị đường «đậm liền» cắt. Lý luận tương tự đối với các đường «đậm đứt» ta cũng có hình vuông kích thước $2 \times 2$ phải có đúng $2$ ô bị đường «đậm đứt» cắt.

Trên Hình 5, ta thấy hình vuông $2 \times 2$ chỉ có thể ở $5$ vị trí: $4$ vị trí góc và $1$ vị trí trung tâm. Với $4$ vị trí góc bình đẳng, nên các bạn chỉ cần xét với $1$ góc nào đó là được, và các bạn thấy rằng nếu hình vuông $2 \times 2$ ở một góc nào đó của bàn cờ thì phần còn lại của bàn cờ có thể chia thành $10$ hình chữ nhật kích thước $6 \times 1$. Nhưng tiếc thay vị trí ở giữa bàn cờ của hình vuông kích thước $2 \times 2$ lại không thể được. Nếu ở vị trí này thì phần còn lại không thể chia thành $10$ hình chữ nhật kích thước $6 \times 1$.

Một ý nghĩ khá hợp lý, tôi đi đến bài toán sau.

## Bài toán 7

**Đề bài.** Một bàn cờ Châu Âu có thể chia thành $9$ hình chữ nhật kích thước $7 \times 1$ và $1$ hình vuông kích thước $1 \times 1$. Tìm các vị trí có thể được của hình vuông này.

*Lời giải.* Tôi vẫn cố gắng dùng cái «mẹo» như ở các bài trên và có kết quả hiệu nghiệm. Các bạn hãy kẻ các đường «đậm liền» và «đậm đứt» như Hình 6.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/101/figures/fig-06-h6.svg' | relative_url }}" alt="Hình 6: Các đường chéo đậm liền và đậm đứt xác định 4 góc bàn cờ cho bài toán 7 (9 hình 7x1 và 1 hình vuông 1x1)">
  <figcaption>Hình 6</figcaption>
</figure>

Nếu chia được bàn cờ theo yêu cầu bài toán 7 thì ta thấy $1$ hình chữ nhật kích thước $7 \times 1$ có đúng $1$ ô bị đường «đậm liền» cắt. Như vậy $9$ hình chữ nhật như thế sẽ có đúng $9$ ô bị đường «đậm liền» cắt. Mà bàn cờ có $10$ ô bị đường «đậm liền» cắt, do đó hình vuông kích thước $1 \times 1$ phải là ô bị đường «đậm liền» cắt. Lý luận tương tự đối với các đường «đậm đứt» ta có hình vuông kích thước $1 \times 1$ phải là ô bị đường «đậm đứt» cắt. Vậy tóm lại hình vuông kích thước $1 \times 1$ phải ở vị trí ô bị cả $2$ đường «đậm liền» và «đậm đứt» cắt. Trên Hình 6 có $4$ vị trí như vậy (bốn góc bàn cờ), và các bạn dễ thấy cả $4$ vị trí này đều thỏa mãn. Phép cắt là đơn giản, xin dành để các bạn.

---

Đến đây có bạn nào nghĩ đến những hình chữ nhật kích thước $8 \times 1$ thì chúng ta thấy ngay câu trả lời khá dễ dàng. Nhưng các bạn hãy suy nghĩ chia bàn cờ thành những hình không phải là hình chữ nhật hay hình vuông mà là những hình chẳng hạn như hình chữ $T$, hình thập tự, v.v… Các bạn sẽ có nhiều kết quả lý thú.

Một điều muốn các bạn hãy suy nghĩ là chúng ta đừng dừng lại trên bàn cờ Châu Âu. Các bạn hãy phát biểu và làm các bài toán mở rộng từ những bài toán ở đây cho những bảng kẻ ô vuông bất kỳ.
