package com.example;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.util.Scanner;

public class Main_jain {
    public static void main(String[] args) {
        String url = "jdbc:sqlite:data/study.db";

        // SQL 문 준비
        String updateSql = "UPDATE book SET price = ? WHERE book_id = ?";
        String insertSql = "INSERT INTO book(title, author, price) VALUES (?, ?, ?)";

        // 하나의 Connection과 Scanner를 전체 작업 동안 사용
        try (Connection con = DriverManager.getConnection(url);
             Scanner sc = new Scanner(System.in)) {

            System.out.println("데이터베이스 연결 성공!");

            // =========================================
            // [작업 1] 책 가격 수정 (UPDATE) - 먼저 실행
            // =========================================
            System.out.println("\n--- [1] 책 가격 수정 ---");
            try (PreparedStatement updatePs = con.prepareStatement(updateSql)) {
                // 1. 사용자 입력 받기
                System.out.print("수정할 책의 ID(book_id)를 입력하세요: ");
                int bookId = sc.nextInt();

                System.out.print("새로운 가격을 입력하세요: ");
                int newPrice = sc.nextInt();
                
                // Scanner 개행 문자 버그 방지 (nextInt 후 nextLine 쓸 때 대비)
                sc.nextLine(); 

                // 2. 파라미터 바인딩
                updatePs.setInt(1, newPrice); // 첫 번째 ?: price
                updatePs.setInt(2, bookId);   // 두 번째 ?: book_id

                // 3. 실행 및 결과 출력
                int updateCount = updatePs.executeUpdate();

                if (updateCount > 0) {
                    System.out.println("✅ " + bookId + "번 책의 가격이 " + newPrice + "원으로 수정되었습니다.");
                } else {
                    System.out.println("⚠️ 해당 ID(" + bookId + ")를 가진 책이 존재하지 않습니다.");
                }
            }

            // =========================================
            // [작업 2] 새 책 등록 (INSERT) - 나중에 실행
            // =========================================
            System.out.println("\n--- [2] 새 책 등록 ---");
            try (PreparedStatement insertPs = con.prepareStatement(insertSql)) {
                insertPs.setString(1, "해리 포터");
                insertPs.setString(2, "J. K. 롤링");
                insertPs.setInt(3, 18000);

                int insertCount = insertPs.executeUpdate();
                System.out.println("✅ " + insertCount + "권 등록 완료!");
            }

        } catch (SQLException e) {
            System.err.println("❌ DB 작업 중 오류 발생: " + e.getMessage());
            e.printStackTrace();
        }
    }
}