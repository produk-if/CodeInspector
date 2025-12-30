"""
Code Preprocessor Module
Handles code cleaning, standardization, and normalization.
"""

import re
from typing import List, Dict, Optional


class CodePreprocessor:
    """Preprocesses code for evaluation."""

    def __init__(self):
        """Initialize Code Preprocessor."""
        pass

    def remove_comments(self, code: str, language: str = 'python') -> str:
        """
        Remove comments from code.

        Args:
            code: Source code string
            language: Programming language (python, java, javascript, cpp)

        Returns:
            Code without comments
        """
        if language in ['python']:
            # Remove single-line comments
            code = re.sub(r'#.*$', '', code, flags=re.MULTILINE)
            # Remove multi-line comments (docstrings)
            code = re.sub(r'""".*?"""', '', code, flags=re.DOTALL)
            code = re.sub(r"'''.*?'''", '', code, flags=re.DOTALL)

        elif language in ['java', 'javascript', 'cpp', 'c', 'typescript']:
            # Remove single-line comments
            code = re.sub(r'//.*$', '', code, flags=re.MULTILINE)
            # Remove multi-line comments
            code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)

        return code

    def remove_blank_lines(self, code: str) -> str:
        """
        Remove blank lines and excessive whitespace.

        Args:
            code: Source code string

        Returns:
            Code without blank lines
        """
        # Remove lines that are only whitespace
        lines = [line for line in code.split('\n') if line.strip()]
        return '\n'.join(lines)

    def normalize_whitespace(self, code: str) -> str:
        """
        Normalize whitespace in code.

        Args:
            code: Source code string

        Returns:
            Code with normalized whitespace
        """
        # Replace multiple spaces with single space
        code = re.sub(r' +', ' ', code)
        # Replace multiple newlines with single newline
        code = re.sub(r'\n+', '\n', code)
        # Remove trailing whitespace
        code = '\n'.join(line.rstrip() for line in code.split('\n'))
        return code.strip()

    def remove_imports(self, code: str, language: str = 'python') -> str:
        """
        Remove import statements from code.

        Args:
            code: Source code string
            language: Programming language

        Returns:
            Code without import statements
        """
        if language == 'python':
            # Remove import and from...import statements
            code = re.sub(r'^import .*$', '', code, flags=re.MULTILINE)
            code = re.sub(r'^from .* import .*$', '', code, flags=re.MULTILINE)

        elif language in ['java']:
            code = re.sub(r'^import .*$', '', code, flags=re.MULTILINE)

        elif language in ['javascript', 'typescript']:
            code = re.sub(r'^import .*$', '', code, flags=re.MULTILINE)
            code = re.sub(r"^import .*from .*$", '', code, flags=re.MULTILINE)

        return code

    def extract_functions(self, code: str, language: str = 'python') -> List[str]:
        """
        Extract function definitions from code.

        Args:
            code: Source code string
            language: Programming language

        Returns:
            List of function code blocks
        """
        functions = []

        if language == 'python':
            # Match function definitions with their bodies (basic implementation)
            pattern = r'def\s+\w+\s*\([^)]*\):\s*\n(?:(?:    |\t).*\n)*'
            functions = re.findall(pattern, code)

        elif language == 'java':
            # Match method definitions
            pattern = r'(?:public|private|protected)?\s*(?:static)?\s*\w+\s+\w+\s*\([^)]*\)\s*\{[^}]*\}'
            functions = re.findall(pattern, code, re.DOTALL)

        elif language in ['javascript', 'typescript']:
            # Match function declarations
            pattern = r'function\s+\w+\s*\([^)]*\)\s*\{[^}]*\}'
            functions.extend(re.findall(pattern, code, re.DOTALL))
            # Match arrow functions
            pattern = r'const\s+\w+\s*=\s*\([^)]*\)\s*=>\s*\{[^}]*\}'
            functions.extend(re.findall(pattern, code, re.DOTALL))

        return functions

    def standardize_code(
        self,
        code: str,
        language: str = 'python',
        remove_comments: bool = True,
        remove_imports: bool = False,
        normalize_ws: bool = True,
        remove_blank: bool = True
    ) -> str:
        """
        Standardize code by applying multiple preprocessing steps.

        Args:
            code: Source code string
            language: Programming language
            remove_comments: Whether to remove comments
            remove_imports: Whether to remove import statements
            normalize_ws: Whether to normalize whitespace
            remove_blank: Whether to remove blank lines

        Returns:
            Standardized code
        """
        processed_code = code

        if remove_comments:
            processed_code = self.remove_comments(processed_code, language)

        if remove_imports:
            processed_code = self.remove_imports(processed_code, language)

        if remove_blank:
            processed_code = self.remove_blank_lines(processed_code)

        if normalize_ws:
            processed_code = self.normalize_whitespace(processed_code)

        return processed_code

    def preprocess_for_codebert(self, code: str, language: str = 'python') -> str:
        """
        Preprocess code specifically for CodeBERT input.

        Args:
            code: Source code string
            language: Programming language

        Returns:
            Preprocessed code ready for CodeBERT
        """
        # For CodeBERT, we typically keep the structure but normalize formatting
        processed = self.standardize_code(
            code,
            language=language,
            remove_comments=False,  # Keep comments as they may contain semantic info
            remove_imports=False,   # Keep imports
            normalize_ws=True,
            remove_blank=True
        )

        # Truncate if too long (CodeBERT has token limits)
        max_length = 10000  # characters
        if len(processed) > max_length:
            processed = processed[:max_length]

        return processed

    def preprocess_for_token_similarity(self, code: str, language: str = 'python') -> str:
        """
        Preprocess code for token-based similarity comparison.

        Args:
            code: Source code string
            language: Programming language

        Returns:
            Preprocessed code ready for tokenization
        """
        # For token similarity, we remove noise but keep the core structure
        processed = self.standardize_code(
            code,
            language=language,
            remove_comments=True,   # Remove comments (noise for token matching)
            remove_imports=True,    # Remove imports (usually similar)
            normalize_ws=True,
            remove_blank=True
        )

        return processed

    def get_language_from_extension(self, extension: str) -> str:
        """
        Get language name from file extension.

        Args:
            extension: File extension (e.g., '.py', '.java')

        Returns:
            Language name
        """
        language_map = {
            '.py': 'python',
            '.java': 'java',
            '.js': 'javascript',
            '.jsx': 'javascript',
            '.ts': 'typescript',
            '.tsx': 'typescript',
            '.cpp': 'cpp',
            '.c': 'c',
            '.go': 'go',
            '.rs': 'rust',
            '.rb': 'ruby',
            '.php': 'php'
        }

        return language_map.get(extension.lower(), 'unknown')

    def detect_language_from_code(self, code: str) -> str:
        """
        Auto-detect programming language from code content.

        Args:
            code: Source code string

        Returns:
            Detected language name
        """
        # Language detection patterns
        patterns = {
            'python': [
                r'\bdef\s+\w+\s*\(',
                r'\bimport\s+\w+',
                r'\bfrom\s+\w+\s+import',
                r'\bif\s+__name__\s*==\s*["\']__main__["\']',
                r'\bprint\s*\(',
                r'\bclass\s+\w+\s*\(',
            ],
            'java': [
                r'\bpublic\s+class\s+\w+',
                r'\bprivate\s+(static\s+)?(void|int|String)',
                r'\bimport\s+java\.',
                r'\bSystem\.out\.println',
                r'\bpublic\s+static\s+void\s+main',
            ],
            'javascript': [
                r'\bfunction\s+\w+\s*\(',
                r'\bconst\s+\w+\s*=',
                r'\blet\s+\w+\s*=',
                r'\bconsole\.log\s*\(',
                r'=>\s*\{',
                r'\brequire\s*\(',
                r'\bexport\s+(default\s+)?',
            ],
            'cpp': [
                r'#include\s*<\w+>',
                r'\bstd::',
                r'\bnamespace\s+std',
                r'\bint\s+main\s*\(',
                r'\bcout\s*<<',
                r'\bcin\s*>>',
            ],
            'c': [
                r'#include\s*<\w+\.h>',
                r'\bint\s+main\s*\(',
                r'\bprintf\s*\(',
                r'\bscanf\s*\(',
            ],
        }

        # Count pattern matches for each language
        scores = {}
        for lang, lang_patterns in patterns.items():
            score = 0
            for pattern in lang_patterns:
                if re.search(pattern, code):
                    score += 1
            scores[lang] = score

        # Return language with highest score
        if max(scores.values()) == 0:
            return 'python'  # Default fallback

        return max(scores, key=scores.get)

    def detect_language_from_filename(self, filename: str) -> str:
        """
        Detect language from filename.

        Args:
            filename: Full filename or path

        Returns:
            Detected language
        """
        import os
        _, ext = os.path.splitext(filename)
        return self.get_language_from_extension(ext)

    def auto_detect_language(
        self,
        code: Optional[str] = None,
        filename: Optional[str] = None,
        github_url: Optional[str] = None
    ) -> str:
        """
        Automatically detect programming language from multiple sources.
        Priority: filename > code content > github_url > default

        Args:
            code: Source code string (optional)
            filename: Filename with extension (optional)
            github_url: GitHub URL (optional)

        Returns:
            Detected language name
        """
        # 1. Try to detect from filename (most reliable)
        if filename:
            lang = self.detect_language_from_filename(filename)
            if lang != 'unknown':
                return lang

        # 2. Try to detect from code content
        if code and code.strip():
            lang = self.detect_language_from_code(code)
            if lang != 'unknown':
                return lang

        # 3. For GitHub URL, extract from repo name patterns
        if github_url:
            # Common patterns in repo names
            url_lower = github_url.lower()
            if 'python' in url_lower or '-py' in url_lower:
                return 'python'
            elif 'java' in url_lower:
                return 'java'
            elif 'javascript' in url_lower or '-js' in url_lower or 'node' in url_lower:
                return 'javascript'
            elif 'cpp' in url_lower or 'c++' in url_lower:
                return 'cpp'

        # Default fallback
        return 'python'

    def merge_code_files(self, code_files: List[Dict[str, str]]) -> str:
        """
        Merge multiple code files into a single string.

        Args:
            code_files: List of dictionaries with 'path' and 'content' keys

        Returns:
            Merged code string
        """
        merged = []

        for file_info in code_files:
            path = file_info.get('path', 'unknown')
            content = file_info.get('content', '')

            merged.append(f"# File: {path}")
            merged.append(content)
            merged.append("")  # Add blank line between files

        return '\n'.join(merged)


# Example usage
if __name__ == "__main__":
    # Example code
    sample_code = """
import os
import sys

# This is a comment
def calculate_sum(a, b):
    '''This function calculates sum'''
    # Add the numbers
    return a + b


def main():
    result = calculate_sum(5, 3)
    print(result)


if __name__ == "__main__":
    main()
    """

    preprocessor = CodePreprocessor()

    print("Original code:")
    print(sample_code)
    print("\n" + "="*50 + "\n")

    print("Standardized code:")
    standardized = preprocessor.standardize_code(sample_code, language='python')
    print(standardized)
    print("\n" + "="*50 + "\n")

    print("Preprocessed for CodeBERT:")
    codebert_ready = preprocessor.preprocess_for_codebert(sample_code)
    print(codebert_ready)
    print("\n" + "="*50 + "\n")

    print("Preprocessed for Token Similarity:")
    token_ready = preprocessor.preprocess_for_token_similarity(sample_code)
    print(token_ready)
